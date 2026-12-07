#!/usr/bin/env python3
"""Gate de aprobaciones por carpeta para Merge Requests en GitLab CE 14.x.

En CE no hay CODEOWNERS con aprobación obligatoria ni approval rules multinivel (funciones de EE),
así que este job las aplica consultando la API.

- Lee la configuración de la RAMA DESTINO (origin/<target>:ci/approvers.yml), no la del MR:
  un MR no puede relajar sus propias reglas.
- Para cada fichero cambiado busca la regla más específica (prefijo más largo) para el destino.
  Sin regla => falla (default deny).
- Exige `approvals_required` aprobaciones de la unión de usuarios y miembros (directos o heredados)
  de los grupos de la regla. El autor del MR no cuenta.
- Falla con código 1 si cualquier regla aplicable no se cumple.

Variables de entorno (GitLab CI): CI_API_V4_URL, CI_PROJECT_ID, CI_MERGE_REQUEST_IID,
CI_MERGE_REQUEST_TARGET_BRANCH_NAME, CI_PROJECT_DIR.
Variable protegida y enmascarada: GITLAB_API_TOKEN (read_api).
Requiere PyYAML.
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

import yaml

API = os.environ["CI_API_V4_URL"].rstrip("/")
PID = os.environ["CI_PROJECT_ID"]
IID = os.environ["CI_MERGE_REQUEST_IID"]
TARGET = os.environ["CI_MERGE_REQUEST_TARGET_BRANCH_NAME"]
TOKEN = os.environ["GITLAB_API_TOKEN"]
PROJECT_DIR = os.environ.get("CI_PROJECT_DIR", ".")
CONFIG_PATH = "ci/approvers.yml"


def api_get(path, params=None):
    """GET a la API v4. Si la respuesta es lista, la pagina completa."""
    params = dict(params or {})
    params.setdefault("per_page", 100)
    items, page = [], 1
    while True:
        params["page"] = page
        req = urllib.request.Request(
            f"{API}{path}?{urllib.parse.urlencode(params)}",
            headers={"PRIVATE-TOKEN": TOKEN},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            next_page = resp.headers.get("X-Next-Page")
        if not isinstance(body, list):
            return body
        items.extend(body)
        if not next_page:
            return items
        page = int(next_page)


def git(*args):
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, cwd=PROJECT_DIR
    ).stdout


def changed_files():
    git("fetch", "--no-tags", "origin", f"+refs/heads/{TARGET}:refs/remotes/origin/{TARGET}")
    out = git("diff", "--name-only", "--diff-filter=ACDMRT", f"origin/{TARGET}...HEAD")
    return [f for f in out.splitlines() if f]


def load_config():
    # Fail closed: si no existe en la rama destino, el gate falla.
    raw = git("show", f"origin/{TARGET}:{CONFIG_PATH}")
    cfg = yaml.safe_load(raw) or {}
    rules = [r for r in cfg.get("rules", []) if TARGET in r.get("targets", [])]
    for r in rules:
        if int(r.get("approvals_required", 0)) < 1:
            raise SystemExit(f"Configuración inválida: approvals_required < 1 en {r.get('path')}")
    return rules


def rule_for(path, rules):
    best = None
    for r in rules:
        if path.startswith(r["path"]) and (best is None or len(r["path"]) > len(best["path"])):
            best = r
    return best


def group_members(group):
    rows = api_get(f"/groups/{urllib.parse.quote(group, safe='')}/members/all")
    return {m["username"] for m in rows}


def main():
    rules = load_config()
    files = changed_files()
    if not files:
        print("Sin cambios respecto al destino: nada que aprobar.")
        return 0

    matched, errors = {}, []
    for f in files:
        rule = rule_for(f, rules)
        if rule is None:
            errors.append(f"{f}: sin regla de aprobación para el destino '{TARGET}' (default deny)")
            continue
        matched.setdefault(rule["path"], {"rule": rule, "files": []})["files"].append(f)

    mr = api_get(f"/projects/{PID}/merge_requests/{IID}")
    author = mr["author"]["username"]
    approvals = api_get(f"/projects/{PID}/merge_requests/{IID}/approvals")
    approved = {a["user"]["username"] for a in approvals.get("approved_by", [])} - {author}

    for path, item in sorted(matched.items()):
        rule = item["rule"]
        approvers = set(rule.get("approvers", {}).get("users", []))
        for group in rule.get("approvers", {}).get("groups", []):
            approvers |= group_members(group)
        got = approved & approvers
        need = int(rule["approvals_required"])
        status = "OK" if len(got) >= need else "FALTA"
        print(f"[{status}] {path} -> {TARGET}: {len(got)}/{need} aprobaciones "
              f"(aprobadores posibles: {len(approvers)}, ficheros: {len(item['files'])})")
        if len(got) < need:
            who = ", ".join(sorted(approvers)) or "(lista vacía)"
            errors.append(f"{path}: faltan {need - len(got)} aprobación(es) de: {who}")

    if errors:
        print("\nGate de aprobaciones NO cumplido:")
        for e in errors:
            print("  - " + e)
        print("Tras aprobar, re-ejecute este job (Retry); el gate no se reevalúa solo.")
        return 1
    print("Gate de aprobaciones cumplido.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
