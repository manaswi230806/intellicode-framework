"""
Analysis Service — Full Pipeline Orchestrator.
Called as a background task when a user triggers analysis.

Pipeline:
  1. Fetch project + upload from DB
  2. Clone / extract source
  3. Run CodeScanner
  4. Chunk + embed into ChromaDB
  5. Generate: docs, diagrams, API docs, test cases, explanations
  6. Persist all results to PostgreSQL
  7. Mark project as complete (or failed)
"""
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models.project import Project, ProjectStatus
from app.models.analysis import (
    RepositoryUpload, AnalysisResult, Documentation,
    UMLDiagram, APIDoc, TestCase, CodeExplanation,
    UploadType, DiagramType, TestType, ExplanationType, ProjectHistory,
)
from app.repository.github.cloner import GitHubCloner
from app.repository.zip.extractor import ZipExtractor
from app.ai.analyzers.code_scanner import CodeScanner
from app.ai.analyzers.code_chunker import chunk_codebase
from app.ai import vector_store
from app.ai.generators.documentation_generator import DocumentationGenerator
from app.ai.generators.diagram_generator import DiagramGenerator
from app.ai.generators.apidoc_generator import APIDocGenerator
from app.ai.generators.testcase_generator import TestCaseGenerator
from app.ai.generators.explanation_generator import ExplanationGenerator
from app.utils.logger import logger
import traceback


class AnalysisService:

    @staticmethod
    def run_full_pipeline(project_id: int):
        """Entry point called by BackgroundTasks."""
        db: Session = SessionLocal()
        try:
            logger.info(f"[Pipeline] Starting full analysis for project {project_id}")
            AnalysisService._pipeline(db, project_id)
        except Exception as e:
            logger.error(f"[Pipeline] FAILED for project {project_id}: {e}\n{traceback.format_exc()}")
            project = db.query(Project).filter(Project.id == project_id).first()
            if project:
                project.status = ProjectStatus.failed
                db.commit()
                _add_history(db, project_id, "analysis_failed", {"error": str(e)})
        finally:
            db.close()

    @staticmethod
    def _pipeline(db: Session, project_id: int):
        project = db.query(Project).filter(Project.id == project_id).first()
        upload = db.query(RepositoryUpload).filter(RepositoryUpload.project_id == project_id).first()

        # ── Step 1: Ingest source ─────────────────────────────────────────────
        logger.info(f"[Pipeline] Step 1: Ingesting source for project {project_id}")
        if upload.upload_type == UploadType.github_url:
            extracted_path = GitHubCloner.clone(upload.source_url)
        else:
            extracted_path = ZipExtractor.extract(upload.file_path)

        upload.extracted_path = extracted_path
        db.commit()
        _add_history(db, project_id, "source_ingested", {"path": extracted_path})

        # ── Step 2: Static scan ────────────────────────────────────────────────
        logger.info(f"[Pipeline] Step 2: Static code scan")
        scanner = CodeScanner(extracted_path)
        scan_result = scanner.scan()
        _add_history(db, project_id, "scan_complete", {"file_count": scan_result["file_count"]})

        # ── Step 3: Save AnalysisResult ────────────────────────────────────────
        logger.info(f"[Pipeline] Step 3: Saving analysis result")
        existing_ar = db.query(AnalysisResult).filter(AnalysisResult.project_id == project_id).first()
        if existing_ar:
            db.delete(existing_ar)
            db.commit()

        ar = AnalysisResult(
            project_id=project_id,
            folder_structure=scan_result["folder_structure"],
            dependencies=scan_result["dependencies"],
            file_count=scan_result["file_count"],
            language_breakdown=scan_result["language_breakdown"],
            detected_frameworks=scan_result["detected_frameworks"],
            code_knowledge_graph=scan_result["knowledge_graph"],
        )
        db.add(ar)
        db.commit()

        # ── Step 4: Embed into ChromaDB ────────────────────────────────────────
        logger.info(f"[Pipeline] Step 4: Embedding codebase into ChromaDB")
        vector_store.delete_collection(project_id)
        documents, ids, metadatas = chunk_codebase(extracted_path)
        if documents:
            vector_store.store_embeddings(project_id, documents, ids, metadatas)
        _add_history(db, project_id, "embeddings_stored", {"chunks": len(documents)})

        # ── Step 5: Documentation ──────────────────────────────────────────────
        logger.info(f"[Pipeline] Step 5: Generating documentation")
        overview = DocumentationGenerator.generate_project_overview(project_id, scan_result)
        arch = DocumentationGenerator.generate_architecture_summary(project_id, scan_result)
        modules = DocumentationGenerator.generate_module_explanations(project_id, scan_result)
        onboarding = DocumentationGenerator.generate_onboarding_guide(project_id, scan_result)

        existing_doc = db.query(Documentation).filter(Documentation.project_id == project_id).first()
        if existing_doc:
            db.delete(existing_doc)
            db.commit()

        doc = Documentation(
            project_id=project_id,
            project_overview=overview,
            architecture_summary=arch,
            module_explanations=modules,
            onboarding_guide=onboarding,
        )
        db.add(doc)
        db.commit()
        _add_history(db, project_id, "documentation_generated", {})

        # ── Step 6: UML Diagrams ───────────────────────────────────────────────
        logger.info(f"[Pipeline] Step 6: Generating UML diagrams")
        # Clear existing
        db.query(UMLDiagram).filter(UMLDiagram.project_id == project_id).delete()
        db.commit()

        class_mermaid = DiagramGenerator.generate_class_diagram(project_id, scan_result)
        seq_mermaid = DiagramGenerator.generate_sequence_diagram(project_id, scan_result)
        comp_mermaid = DiagramGenerator.generate_component_diagram(project_id, scan_result)

        for dtype, name, code in [
            (DiagramType.class_diagram, "Class Diagram", class_mermaid),
            (DiagramType.sequence, "Sequence Diagram", seq_mermaid),
            (DiagramType.component, "Component Diagram", comp_mermaid),
        ]:
            db.add(UMLDiagram(project_id=project_id, diagram_type=dtype, diagram_name=name, mermaid_code=code))
        db.commit()
        _add_history(db, project_id, "diagrams_generated", {})

        # ── Step 7: API Documentation ─────────────────────────────────────────
        logger.info(f"[Pipeline] Step 7: Generating API documentation")
        db.query(APIDoc).filter(APIDoc.project_id == project_id).delete()
        db.commit()

        api_docs = APIDocGenerator.generate_api_docs(project_id, scan_result)
        for adoc in api_docs:
            db.add(APIDoc(
                project_id=project_id,
                endpoint_path=adoc["endpoint_path"],
                method=adoc["method"],
                description=adoc["description"],
                request_schema=adoc["request_schema"],
                response_schema=adoc["response_schema"],
            ))
        db.commit()
        _add_history(db, project_id, "api_docs_generated", {"count": len(api_docs)})

        # ── Step 8: Test Cases ────────────────────────────────────────────────
        logger.info(f"[Pipeline] Step 8: Generating test cases")
        db.query(TestCase).filter(TestCase.project_id == project_id).delete()
        db.commit()

        test_cases = TestCaseGenerator.generate_test_cases(project_id, scan_result)
        for tc in test_cases:
            if tc:
                db.add(TestCase(
                    project_id=project_id,
                    test_type=tc["test_type"],
                    target_file=tc["target_file"],
                    target_function=tc.get("target_function"),
                    test_code=tc["test_code"],
                ))
        db.commit()
        _add_history(db, project_id, "test_cases_generated", {"count": len(test_cases)})

        # ── Step 9: Code Explanations ─────────────────────────────────────────
        logger.info(f"[Pipeline] Step 9: Generating code explanations")
        db.query(CodeExplanation).filter(CodeExplanation.project_id == project_id).delete()
        db.commit()

        explanations = ExplanationGenerator.generate_explanations(project_id, scan_result)
        for exp in explanations:
            db.add(CodeExplanation(
                project_id=project_id,
                file_path=exp["file_path"],
                explanation_type=exp["explanation_type"],
                target_name=exp["target_name"],
                explanation=exp["explanation"],
            ))
        db.commit()
        _add_history(db, project_id, "explanations_generated", {"count": len(explanations)})

        # ── Step 10: Mark complete ────────────────────────────────────────────
        project.status = ProjectStatus.complete
        db.commit()
        _add_history(db, project_id, "analysis_complete", {})
        logger.info(f"[Pipeline] COMPLETE for project {project_id}")


def _add_history(db: Session, project_id: int, action: str, metadata: dict):
    h = ProjectHistory(project_id=project_id, action=action, event_metadata=metadata)
    db.add(h)
    db.commit()
