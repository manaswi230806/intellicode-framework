"""
Static code scanner.
Walks the extracted codebase and extracts:
  - folder structure
  - language breakdown
  - detected frameworks
  - dependency files
  - API route patterns
  - database model patterns
  - function/class names (first pass AST)
"""
import os, re, json
from collections import defaultdict
from typing import Dict, List, Tuple
from app.utils.logger import logger

# File extension → language
LANGUAGE_MAP = {
    ".py": "Python", ".js": "JavaScript", ".ts": "TypeScript",
    ".jsx": "JavaScript", ".tsx": "TypeScript", ".java": "Java",
    ".cs": "C#", ".cpp": "C++", ".c": "C", ".go": "Go",
    ".rb": "Ruby", ".php": "PHP", ".rs": "Rust", ".kt": "Kotlin",
    ".swift": "Swift", ".html": "HTML", ".css": "CSS", ".scss": "SCSS",
    ".json": "JSON", ".yaml": "YAML", ".yml": "YAML", ".sql": "SQL",
    ".md": "Markdown", ".sh": "Shell",
}

# Dependency file → framework/ecosystem
DEPENDENCY_FILES = {
    "requirements.txt": "Python/pip",
    "Pipfile": "Python/pipenv",
    "pyproject.toml": "Python/poetry",
    "package.json": "Node.js/npm",
    "pom.xml": "Java/Maven",
    "build.gradle": "Java/Gradle",
    "Gemfile": "Ruby/bundler",
    "composer.json": "PHP/composer",
    "go.mod": "Go modules",
    "Cargo.toml": "Rust/cargo",
    "*.csproj": ".NET",
}

# Framework detection by file patterns / content signals
FRAMEWORK_SIGNALS = {
    "Django": ["django", "INSTALLED_APPS", "urls.py", "manage.py"],
    "FastAPI": ["fastapi", "APIRouter", "@app.get", "@router"],
    "Flask": ["flask", "Flask(", "@app.route"],
    "Express": ["express()", "app.use(", "router.get"],
    "React": ["import React", "from 'react'", "useState", "jsx"],
    "Vue": ["Vue.component", "createApp", ".vue"],
    "Spring Boot": ["@SpringBootApplication", "@RestController", "spring-boot"],
    "Laravel": ["Illuminate", "artisan", "eloquent"],
    "Rails": ["ActiveRecord", "ApplicationController", "routes.rb"],
    "Next.js": ["next/router", "getServerSideProps", "next.config"],
    "SQLAlchemy": ["SQLAlchemy", "declarative_base", "Column("],
    "Prisma": ["prisma", "@prisma/client"],
    "MongoDB": ["mongoose", "MongoClient"],
    "PostgreSQL": ["psycopg2", "pg", "postgres"],
    "Redis": ["redis", "Redis("],
    "Docker": ["Dockerfile", "docker-compose"],
    "Kubernetes": ["kubectl", "k8s", ".yaml apiVersion"],
}

# API route patterns per framework
API_PATTERNS = [
    (r'@app\.(get|post|put|delete|patch)\(["\']([^"\']+)["\']', "FastAPI/Flask"),
    (r'@router\.(get|post|put|delete|patch)\(["\']([^"\']+)["\']', "FastAPI Router"),
    (r'router\.(get|post|put|delete|patch)\(["\']([^"\']+)["\']', "Express"),
    (r'path\(["\']([^"\']+)["\'],', "Django URL"),
    (r'@(Get|Post|Put|Delete|Patch)\(["\']([^"\']+)["\']', "NestJS/Spring"),
    (r'Route::(?:get|post|put|delete)\(["\']([^"\']+)["\']', "Laravel"),
]

IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "env",
               ".idea", ".vscode", "dist", "build", ".next", "coverage", "target"}


class CodeScanner:

    def __init__(self, root_path: str):
        self.root = root_path

    def scan(self) -> Dict:
        logger.info(f"Starting scan of: {self.root}")
        structure = self._build_tree(self.root)
        lang_breakdown, file_list = self._count_languages()
        dependencies = self._find_dependencies()
        frameworks = self._detect_frameworks(file_list)
        api_endpoints = self._detect_apis(file_list)
        knowledge_graph = self._build_knowledge_graph(file_list)

        result = {
            "folder_structure": structure,
            "language_breakdown": lang_breakdown,
            "file_count": sum(lang_breakdown.values()),
            "dependencies": dependencies,
            "detected_frameworks": list(frameworks),
            "api_endpoints": api_endpoints,
            "knowledge_graph": knowledge_graph,
        }
        logger.info(f"Scan complete: {result['file_count']} files, {len(frameworks)} frameworks")
        return result

    def _build_tree(self, path: str, depth: int = 0, max_depth: int = 6) -> Dict:
        if depth > max_depth:
            return {}
        name = os.path.basename(path)
        if name in IGNORE_DIRS:
            return {}
        node = {"name": name, "type": "directory", "children": []}
        try:
            entries = sorted(os.scandir(path), key=lambda e: (not e.is_dir(), e.name))
            for entry in entries:
                if entry.name.startswith(".") or entry.name in IGNORE_DIRS:
                    continue
                if entry.is_dir():
                    child = self._build_tree(entry.path, depth + 1, max_depth)
                    if child:
                        node["children"].append(child)
                else:
                    ext = os.path.splitext(entry.name)[1].lower()
                    node["children"].append({
                        "name": entry.name,
                        "type": "file",
                        "language": LANGUAGE_MAP.get(ext, "Other"),
                        "size": entry.stat().st_size,
                    })
        except PermissionError:
            pass
        return node

    def _count_languages(self) -> Tuple[Dict, List[str]]:
        lang_count = defaultdict(int)
        file_paths = []
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
            for fname in filenames:
                ext = os.path.splitext(fname)[1].lower()
                lang = LANGUAGE_MAP.get(ext)
                if lang:
                    lang_count[lang] += 1
                    file_paths.append(os.path.join(dirpath, fname))
        return dict(lang_count), file_paths

    def _find_dependencies(self) -> Dict:
        deps = {}
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
            for fname in filenames:
                if fname in DEPENDENCY_FILES:
                    fpath = os.path.join(dirpath, fname)
                    try:
                        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                            content = f.read()
                        rel_path = os.path.relpath(fpath, self.root)
                        deps[rel_path] = self._parse_dependencies(fname, content)
                    except Exception:
                        pass
        return deps

    def _parse_dependencies(self, filename: str, content: str) -> List[str]:
        deps = []
        if filename == "requirements.txt":
            for line in content.splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    deps.append(line.split("==")[0].split(">=")[0].split("<=")[0].strip())
        elif filename == "package.json":
            try:
                data = json.loads(content)
                deps = list(data.get("dependencies", {}).keys()) + list(data.get("devDependencies", {}).keys())
            except Exception:
                pass
        elif filename == "pom.xml":
            deps = re.findall(r"<artifactId>([^<]+)</artifactId>", content)
        elif filename == "go.mod":
            deps = re.findall(r"require\s+(\S+)", content)
        return deps[:50]  # cap at 50

    def _detect_frameworks(self, file_paths: List[str]) -> set:
        detected = set()
        combined_content = ""
        file_names = [os.path.basename(p) for p in file_paths]

        for fp in file_paths[:200]:  # scan first 200 files for speed
            try:
                with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                    combined_content += f.read(3000)  # first 3KB per file
            except Exception:
                pass

        for framework, signals in FRAMEWORK_SIGNALS.items():
            for sig in signals:
                if sig in combined_content or sig in str(file_names):
                    detected.add(framework)
                    break
        return detected

    def _detect_apis(self, file_paths: List[str]) -> List[Dict]:
        endpoints = []
        for fp in file_paths:
            ext = os.path.splitext(fp)[1].lower()
            if ext not in (".py", ".js", ".ts", ".java", ".php", ".rb"):
                continue
            try:
                with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            except Exception:
                continue
            for pattern, framework in API_PATTERNS:
                matches = re.finditer(pattern, content, re.IGNORECASE)
                for m in matches:
                    groups = m.groups()
                    method = groups[0].upper() if len(groups) > 1 else "GET"
                    path = groups[-1]
                    endpoints.append({
                        "method": method,
                        "path": path,
                        "file": os.path.relpath(fp, self.root),
                        "framework": framework,
                    })
        return endpoints[:100]  # cap at 100 endpoints

    def _build_knowledge_graph(self, file_paths: List[str]) -> Dict:
        """Build a simplified knowledge graph of files, classes, and functions."""
        nodes = []
        edges = []

        for fp in file_paths[:150]:
            ext = os.path.splitext(fp)[1].lower()
            rel = os.path.relpath(fp, self.root)
            file_node_id = f"file:{rel}"
            nodes.append({"id": file_node_id, "type": "file", "label": rel})

            if ext == ".py":
                nodes_e, edges_e = self._parse_python(fp, rel, file_node_id)
                nodes.extend(nodes_e)
                edges.extend(edges_e)

        return {"nodes": nodes[:500], "edges": edges[:1000]}

    def _parse_python(self, fp: str, rel: str, file_node_id: str) -> Tuple[List, List]:
        nodes, edges = [], []
        try:
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except Exception:
            return nodes, edges

        # Classes
        for m in re.finditer(r"^class\s+(\w+)", content, re.MULTILINE):
            cname = m.group(1)
            cid = f"class:{rel}:{cname}"
            nodes.append({"id": cid, "type": "class", "label": cname, "file": rel})
            edges.append({"source": file_node_id, "target": cid, "relation": "defines"})

        # Functions (top-level and methods)
        for m in re.finditer(r"^(?:    )?def\s+(\w+)\s*\(", content, re.MULTILINE):
            fname = m.group(1)
            fid = f"func:{rel}:{fname}"
            nodes.append({"id": fid, "type": "function", "label": fname, "file": rel})
            edges.append({"source": file_node_id, "target": fid, "relation": "defines"})

        # Imports
        for m in re.finditer(r"^(?:from\s+(\S+)\s+)?import\s+(\S+)", content, re.MULTILINE):
            module = m.group(1) or m.group(2)
            edges.append({"source": file_node_id, "target": f"module:{module}", "relation": "imports"})

        return nodes, edges
