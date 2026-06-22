"""
Code Explanation generator.
Explains files, classes, and functions in plain English.
"""
from app.ai import groq_client, vector_store
from typing import List, Dict
import json


class ExplanationGenerator:

    @staticmethod
    def generate_explanations(project_id: int, scan_result: dict) -> List[Dict]:
        graph = scan_result.get("knowledge_graph", {})
        nodes = graph.get("nodes", [])
        generated = []

        # File explanations (top 10 files)
        file_nodes = [n for n in nodes if n.get("type") == "file"][:10]
        for node in file_nodes:
            fpath = node["label"]
            context = vector_store.query_context(project_id, f"file {fpath}", n_results=3)
            prompt = f"""
Explain the file `{fpath}` in 3-5 sentences for a developer who is new to this codebase.
Cover: its primary purpose, what it exports/provides, and how it connects to the rest of the system.

Code context:
{chr(10).join(context[:2])}
"""
            try:
                explanation = groq_client.generate(prompt, max_tokens=300)
                generated.append({
                    "file_path": fpath,
                    "explanation_type": "file",
                    "target_name": fpath,
                    "explanation": explanation,
                })
            except Exception:
                pass

        # Class explanations (top 8 classes)
        class_nodes = [n for n in nodes if n.get("type") == "class"][:8]
        for node in class_nodes:
            cname = node["label"]
            cfile = node.get("file", "")
            context = vector_store.query_context(project_id, f"class {cname} attributes methods", n_results=3)
            prompt = f"""
Explain the class `{cname}` in `{cfile}` in 3-5 sentences.
Cover: its role in the system, its key methods, what it represents (data model, service, controller, etc.), and how it's used.

Code context:
{chr(10).join(context[:2])}
"""
            try:
                explanation = groq_client.generate(prompt, max_tokens=300)
                generated.append({
                    "file_path": cfile,
                    "explanation_type": "class",
                    "target_name": cname,
                    "explanation": explanation,
                })
            except Exception:
                pass

        # Function explanations (top 10 functions)
        func_nodes = [n for n in nodes if n.get("type") == "function"][:10]
        for node in func_nodes:
            fname = node["label"]
            ffile = node.get("file", "")
            context = vector_store.query_context(project_id, f"function {fname} parameters return logic", n_results=3)
            prompt = f"""
Explain the function `{fname}` in `{ffile}` in 2-3 sentences.
Cover: what it does, its parameters, what it returns, and any important side effects.

Code context:
{chr(10).join(context[:2])}
"""
            try:
                explanation = groq_client.generate(prompt, max_tokens=200)
                generated.append({
                    "file_path": ffile,
                    "explanation_type": "function",
                    "target_name": fname,
                    "explanation": explanation,
                })
            except Exception:
                pass

        return generated
