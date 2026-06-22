"""
Test Case generator.
Generates unit, integration, and edge case tests for detected functions.
"""
from app.ai import groq_client, vector_store
from typing import List, Dict
import json


class TestCaseGenerator:

    @staticmethod
    def generate_test_cases(project_id: int, scan_result: dict) -> List[Dict]:
        graph = scan_result.get("knowledge_graph", {})
        nodes = graph.get("nodes", [])
        functions = [n for n in nodes if n.get("type") == "function"][:20]
        frameworks = scan_result.get("detected_frameworks", [])

        # Determine test framework
        test_framework = "pytest" if "FastAPI" in frameworks or "Django" in frameworks or "Flask" in frameworks else "jest"

        generated = []
        for func_node in functions:
            fname = func_node["label"]
            ffile = func_node.get("file", "")

            context = vector_store.query_context(
                project_id,
                f"function {fname} implementation logic parameters return",
                n_results=4,
            )

            # Unit test
            unit = TestCaseGenerator._gen_test(project_id, fname, ffile, "unit", test_framework, context)
            if unit:
                generated.append(unit)

            # Edge case
            edge = TestCaseGenerator._gen_test(project_id, fname, ffile, "edge", test_framework, context)
            if edge:
                generated.append(edge)

        # Integration tests (one per major API group)
        api_endpoints = scan_result.get("api_endpoints", [])
        if api_endpoints:
            integration = TestCaseGenerator._gen_integration_tests(project_id, api_endpoints[:5], test_framework)
            generated.extend(integration)

        return generated

    @staticmethod
    def _gen_test(project_id: int, fname: str, ffile: str, test_type: str, framework: str, context: List[str]) -> Dict:
        if test_type == "unit":
            instruction = f"Write a {framework} unit test for the `{fname}` function. Test the happy path with valid inputs."
        else:
            instruction = f"Write a {framework} test for the `{fname}` function covering edge cases: empty inputs, null values, boundary conditions, and error handling."

        prompt = f"""
{instruction}

## Function: `{fname}` in `{ffile}`

## Implementation Context:
{chr(10).join(context[:3])}

Output ONLY the test code. No explanation.
Use proper {framework} test syntax with assertions.
"""
        try:
            code = groq_client.generate_structured(prompt, max_tokens=600)
            return {
                "test_type": test_type,
                "target_file": ffile,
                "target_function": fname,
                "test_code": code,
            }
        except Exception:
            return None

    @staticmethod
    def _gen_integration_tests(project_id: int, endpoints: List[Dict], framework: str) -> List[Dict]:
        context = vector_store.query_context(project_id, "API endpoint request response integration test", n_results=5)
        endpoint_list = "\n".join([f"- {e['method']} {e['path']}" for e in endpoints])

        prompt = f"""
Write integration tests for these API endpoints using {framework} (with httpx/TestClient if FastAPI, or supertest if Express).

## Endpoints:
{endpoint_list}

## Context:
{chr(10).join(context[:3])}

Output ONLY the test code. Include setup/teardown, authentication headers, and assertions for status codes and response structure.
"""
        try:
            code = groq_client.generate_structured(prompt, max_tokens=1000)
            return [{
                "test_type": "integration",
                "target_file": "API Integration Tests",
                "target_function": "multiple endpoints",
                "test_code": code,
            }]
        except Exception:
            return []
