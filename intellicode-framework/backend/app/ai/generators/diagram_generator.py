"""
UML Diagram generator.
Generates Mermaid.js diagrams: Class, Sequence, Component.
"""
from app.ai import groq_client, vector_store
import json


class DiagramGenerator:

    @staticmethod
    def generate_class_diagram(project_id: int, scan_result: dict) -> str:
        graph = scan_result.get("knowledge_graph", {})
        nodes = graph.get("nodes", [])
        classes = [n for n in nodes if n.get("type") == "class"][:20]
        context = vector_store.query_context(project_id, "class definition attributes methods inheritance", n_results=10)

        prompt = f"""
Generate a Mermaid.js Class Diagram for this codebase.

## Classes Found:
{json.dumps([c['label'] for c in classes], indent=2)}

## Code Context (class definitions):
{chr(10).join(context[:8])}

## Instructions:
- Output ONLY valid Mermaid classDiagram syntax
- Include the most important classes (max 12)
- Show key attributes and methods (use + for public, - for private)
- Show inheritance (--|>) and relationships (-->)
- Do NOT include any explanation, only the Mermaid code block

Example format:
classDiagram
    class User {{
        +int id
        +String email
        +login()
        +logout()
    }}
    User --> Project
"""
        result = groq_client.generate_structured(prompt)
        # Clean up markdown code blocks if present
        result = _clean_mermaid(result)
        return result

    @staticmethod
    def generate_sequence_diagram(project_id: int, scan_result: dict) -> str:
        apis = scan_result.get("api_endpoints", [])[:5]
        context = vector_store.query_context(project_id, "request response flow authentication middleware controller service", n_results=8)

        prompt = f"""
Generate a Mermaid.js Sequence Diagram showing the main request flow in this application.

## Detected API Endpoints:
{json.dumps(apis, indent=2)}

## Code Flow Context:
{chr(10).join(context[:6])}

## Instructions:
- Output ONLY valid Mermaid sequenceDiagram syntax
- Show the flow: Client → API → Service → Database → Response
- Include the most important use case (e.g., user login or main feature flow)
- Use meaningful participant names
- Do NOT include any explanation

Example:
sequenceDiagram
    participant Client
    participant API
    participant Service
    participant DB
    Client->>API: POST /login
    API->>Service: authenticate(email, password)
    Service->>DB: SELECT user WHERE email=?
    DB-->>Service: User record
    Service-->>API: JWT token
    API-->>Client: 200 OK + token
"""
        result = groq_client.generate_structured(prompt)
        return _clean_mermaid(result)

    @staticmethod
    def generate_component_diagram(project_id: int, scan_result: dict) -> str:
        structure = scan_result.get("folder_structure", {})
        frameworks = scan_result.get("detected_frameworks", [])
        context = vector_store.query_context(project_id, "service module component layer integration", n_results=6)

        prompt = f"""
Generate a Mermaid.js Component/Architecture Diagram for this codebase.

## Detected Frameworks: {frameworks}
## Top-level Structure: {json.dumps([c['name'] for c in structure.get('children', [])[:12]])}

## Context:
{chr(10).join(context[:4])}

## Instructions:
- Output ONLY valid Mermaid graph TD (top-down) syntax
- Show main components and their relationships
- Group by layer (Frontend, Backend, Database, External Services)
- Do NOT include any explanation

Example:
graph TD
    FE[React Frontend] --> API[FastAPI Backend]
    API --> DB[(PostgreSQL)]
    API --> VDB[(ChromaDB)]
    API --> AI[Gemini AI]
"""
        result = groq_client.generate_structured(prompt)
        return _clean_mermaid(result)


def _clean_mermaid(text: str) -> str:
    """Remove markdown code fences from Mermaid output."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        # Remove first and last line (``` markers)
        lines = [l for l in lines if not l.strip().startswith("```")]
        text = "\n".join(lines).strip()
    return text
