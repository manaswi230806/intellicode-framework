"""
API Documentation generator.
Analyzes detected endpoints and generates structured API documentation.
"""
from app.ai import groq_client, vector_store
from typing import List, Dict
import json


class APIDocGenerator:

    @staticmethod
    def generate_api_docs(project_id: int, scan_result: dict) -> List[Dict]:
        endpoints = scan_result.get("api_endpoints", [])
        if not endpoints:
            return []

        generated = []
        for endpoint in endpoints[:30]:  # max 30 endpoints
            method = endpoint.get("method", "GET")
            path = endpoint.get("path", "/")
            file_path = endpoint.get("file", "")

            # Get relevant code context for this endpoint
            context = vector_store.query_context(
                project_id,
                f"{method} {path} request response schema validation",
                n_results=5,
            )

            prompt = f"""
You are an API documentation expert. Document the following API endpoint.

## Endpoint:
- Method: {method}
- Path: {path}
- File: {file_path}

## Relevant Code Context:
{chr(10).join(context[:3])}

## Generate a JSON object with this exact structure:
{{
  "description": "What this endpoint does (1-2 sentences)",
  "request_schema": {{
    "headers": {{"Authorization": "Bearer <token>"}},
    "body": {{}} or {{"field": "type description"}},
    "params": {{}} or {{"param": "description"}}
  }},
  "response_schema": {{
    "200": {{"description": "Success", "example": {{}}}},
    "400": {{"description": "Bad request"}},
    "401": {{"description": "Unauthorized"}}
  }}
}}

Output ONLY the JSON object, no other text.
"""
            try:
                raw = groq_client.generate_structured(prompt, max_tokens=800)
                # Strip markdown fences
                raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
                data = json.loads(raw)
                generated.append({
                    "endpoint_path": path,
                    "method": method,
                    "description": data.get("description", ""),
                    "request_schema": data.get("request_schema", {}),
                    "response_schema": data.get("response_schema", {}),
                })
            except Exception as e:
                generated.append({
                    "endpoint_path": path,
                    "method": method,
                    "description": f"Auto-detected {method} endpoint at {path}",
                    "request_schema": {},
                    "response_schema": {"200": {"description": "Success"}},
                })

        return generated
