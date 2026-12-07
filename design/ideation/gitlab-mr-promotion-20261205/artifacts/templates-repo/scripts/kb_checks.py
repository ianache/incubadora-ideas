#!/usr/bin/env python3
"""Consistencia de la KB OKF para el pipeline.

Comprueba: frontmatter y perfil STD-OKF-001 (reutiliza validate_okf.validate), IDs únicos,
referencias `related`/`supersedes` resolubles y escaneo básico de secretos.
Uso: kb_checks.py --roots <carpetas KB> [--publication]
Requiere PyYAML.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_okf import validate  # noqa: E402

SKIP_NAMES = {"index.md", "log.md"}
SECRET_PATTERNS = {
    "gitlab-pat": r"glpat-[0-9A-Za-z_\-]{20}",
    "aws-access-key": r"AKIA[0-9A-Z]{16}",
    "private-key": r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
}


def frontmatter(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return {}
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--roots", nargs="+", required=True)
    ap.add_argument("--publication", action="store_true")
    args = ap.parse_args()

    missing = [r for r in args.roots if not Path(r).is_dir()]
    if missing:
        print(f"Raíces de KB inexistentes: {', '.join(missing)}")
        return 1

    files = sorted(
        p for root in args.roots for p in Path(root).rglob("*.md") if p.name not in SKIP_NAMES
    )
    problems, ids, refs = [], {}, []
    for p in files:
        text = p.read_text(encoding="utf-8")
        for name, pattern in SECRET_PATTERNS.items():
            if re.search(pattern, text):
                problems.append(f"{p}: posible secreto ({name})")
        for issue in validate(str(p), args.publication):
            problems.append(f"{p}: {issue}")
        data = frontmatter(text)
        doc_id = data.get("id")
        if isinstance(doc_id, str) and doc_id:
            if doc_id in ids:
                problems.append(f"{p}: id duplicado '{doc_id}' (también en {ids[doc_id]})")
            ids[doc_id] = p
        for key in ("related", "supersedes"):
            for ref in data.get(key) or []:
                if isinstance(ref, str):
                    refs.append((p, ref))

    for p, ref in refs:
        if ref not in ids:
            problems.append(f"{p}: referencia no resoluble '{ref}'")

    print(f"{len(files)} documentos, {len(ids)} ids, {len(problems)} problema(s)"
          f"{' (publicación)' if args.publication else ''}")
    for item in problems:
        print("  - " + item)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
