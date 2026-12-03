from __future__ import annotations
import ast
from pathlib import Path

def index_repository(root: str | Path) -> dict:
    base=Path(root).resolve(); rows=[]
    for path in sorted(base.rglob("*.py")):
        if any(part in {".git", ".venv", "venv", "__pycache__", "site-packages"} for part in path.parts): continue
        try: source=path.read_text(encoding="utf-8")
        except (OSError, UnicodeError): continue
        try: tree=ast.parse(source, filename=str(path))
        except SyntaxError as exc:
            rows.append({"path":str(path.relative_to(base)),"parse_error":f"line {exc.lineno}: {exc.msg}","symbols":[],"imports":[]}); continue
        symbols=[]; imports=[]
        for node in ast.walk(tree):
            if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                symbols.append({"name":node.name,"kind":type(node).__name__.replace('Def','').lower(),"line":node.lineno})
            elif isinstance(node,ast.Import): imports.extend(alias.name for alias in node.names)
            elif isinstance(node,ast.ImportFrom): imports.append('.'*node.level+(node.module or ''))
        rows.append({"path":str(path.relative_to(base)),"symbols":sorted(symbols,key=lambda x:(x['line'],x['name'])),"imports":sorted(set(imports))})
    # Keep generated indexes portable and avoid exposing the caller's local path.
    return {"root":".","python_files":len(rows),"files":rows}

def search(index: dict, query: str) -> list[dict]:
    q=query.strip().casefold(); out=[]
    if not q: raise ValueError('query must not be empty')
    for file in index.get('files',[]):
        for sym in file.get('symbols',[]):
            if q in sym['name'].casefold(): out.append({**sym,'path':file['path']})
    return out
