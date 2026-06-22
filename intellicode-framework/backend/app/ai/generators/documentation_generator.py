"""
Documentation generator.
Generates: Project Overview, Architecture Summary, Module Explanations, Onboarding Guide.
"""
from app.ai import groq_client, vector_store
from app.utils.logger import logger
import json


class DocumentationGenerator:

    @staticmethod
    def generate_project_overview(project_id: int, scan_result: dict) -> str:
        context = vector_store.query_context(project_id, "project purpose main functionality overview", n_results=8)
        prompt = f"""
You are a senior software architect analyzing a codebase. Based on the following analysis data and code context, write a comprehensive Project Overview.

## Analysis Data:
- Languages: {json.dumps(scan_result.get('language_breakdown', {}), indent=2)}
- Frameworks Detected: {scan_result.get('detected_frameworks', [])}
- Total Files: {scan_result.get('file_count', 0)}
- API Endpoints Found: {len(scan_result.get('api_endpoints', []))}

## Relevant Code Context:
{chr(10).join(context[:5])}

## Task:
Write a 300-500 word Project Overview covering:
1. What this project does
2. Its main purpose and target users
3. Key technologies used
4. High-level architecture approach
5. Notable features

Use clear, professional language suitable for a developer onboarding document.
"""
        return groq_client.generate(prompt)

    @staticmethod
    def generate_architecture_summary(project_id: int, scan_result: dict) -> str:
        context = vector_store.query_context(project_id, "architecture layers services database models routes", n_results=10)
        prompt = f"""
You are a senior software architect. Analyze this codebase and generate a detailed Architecture Summary.

## Codebase Data:
- Folder Structure (top-level): {json.dumps(scan_result.get('folder_structure', {}).get('children', [])[:10], indent=2)}
- Frameworks: {scan_result.get('detected_frameworks', [])}
- Dependencies: {list(scan_result.get('dependencies', {}).keys())}

## Relevant Code Samples:
{chr(10).join(context[:8])}

## Task:
Write a thorough Architecture Summary covering:
1. Overall architectural pattern (MVC, Clean Architecture, Microservices, etc.)
2. Layer breakdown and responsibilities
3. Data flow description
4. Database design approach
5. External integrations
6. Security considerations

Format with clear headings and bullet points.
"""
        return groq_client.generate(prompt)

    @staticmethod
    def generate_module_explanations(project_id: int, scan_result: dict) -> dict:
        graph = scan_result.get("knowledge_graph", {})
        nodes = graph.get("nodes", [])
        file_nodes = [n for n in nodes if n.get("type") == "file"][:15]

        explanations = {}
        for node in file_nodes:
            file_path = node["label"]
            context = vector_store.query_context(project_id, f"file {file_path} purpose functions", n_results=4)
            prompt = f"""
Explain the purpose and role of the file `{file_path}` in one concise paragraph (2-4 sentences).
Focus on: what it does, what it exports/provides, and how it fits into the project.

Code context:
{chr(10).join(context[:2])}
"""
            try:
                explanations[file_path] = groq_client.generate(prompt, max_tokens=300)
            except Exception as e:
                logger.warning(f"Module explanation failed for {file_path}: {e}")
                explanations[file_path] = f"Could not generate explanation: {e}"

        return explanations

    @staticmethod
    def generate_onboarding_guide(project_id: int, scan_result: dict) -> str:
        deps = scan_result.get("dependencies", {})
        frameworks = scan_result.get("detected_frameworks", [])
        context = vector_store.query_context(project_id, "setup installation environment configuration entry point", n_results=8)

        prompt = f"""
You are a developer experience engineer. Create a comprehensive Onboarding Guide for a new developer joining this project.

## Project Info:
- Frameworks: {frameworks}
- Dependency Files: {list(deps.keys())}
- Sample Dependencies: {list(list(deps.values())[0])[:10] if deps else []}

## Code Context (README, config, setup files):
{chr(10).join(context[:6])}

## Generate an Onboarding Guide with these sections:
1. **Prerequisites** — Required tools, language runtimes, and accounts
2. **Getting Started** — Step-by-step setup instructions
3. **Environment Configuration** — Key environment variables and config files
4. **Running the Project** — How to start development and production servers
5. **Project Structure** — Which directories to focus on first
6. **Important Files** — Top 5 most important files to read first
7. **Learning Path** — Suggested order to explore the codebase

Be specific and actionable. Use numbered lists and code blocks where appropriate.
"""
        return groq_client.generate(prompt)
