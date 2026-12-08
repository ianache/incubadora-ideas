"""E3 — Gobierno de cambios por flujo git-flow (C05).

Hipótesis H3: 3 de 3 cambios de prueba (alta, modificación, retirada) completan el flujo
develop -> release -> main con entrada en log.md y superseded_by válido.

Limitación: esto usa merges locales en un repositorio temporal. NO prueba MR de GitLab ni
aprobaciones reales: la regla "solo human:ianache aprueba release y main" se registra en el
mensaje del merge y no se impone aquí. Escribe results/e3.json.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "tools"))
from okf_check import check_kb  # noqa: E402

KB = ROOT / "kb-central"
ENV = dict(os.environ, GIT_AUTHOR_NAME="prueba", GIT_AUTHOR_EMAIL="prueba@local",
           GIT_COMMITTER_NAME="prueba", GIT_COMMITTER_EMAIL="prueba@local")


def git(repo, *args, check=True):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=ENV)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r


def append_log(repo, line):
    with open(repo / "log.md", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def commit(repo, msg):
    git(repo, "add", "-A")
    git(repo, "commit", "-m", msg)


def promote(repo, change_id, colaborador="colaborador", aprobador="human:ianache"):
    """Simula MR: colaborador -> develop; develop -> release y release -> main aprobados por el patrocinador."""
    git(repo, "checkout", "develop")
    git(repo, "merge", "--no-ff", "-m", f"MR {change_id} a develop (autor: {colaborador})", change_id)
    git(repo, "checkout", "release")
    git(repo, "merge", "--no-ff", "-m", f"MR {change_id} a release (aprobado por {aprobador})", "develop")
    git(repo, "checkout", "main")
    git(repo, "merge", "--no-ff", "-m", f"MR {change_id} a main (aprobado por {aprobador})", "release")


def verify(repo):
    return check_kb(repo)


def change_alta(repo):
    git(repo, "checkout", "-b", "feature/alta-throughput", "develop")
    (repo / "kpi" / "throughput.md").write_text(
        '---\ntype: kpi\nid: throughput\nnombre: Throughput\nunidad: items\n'
        'objetivo: objetivos/entrega-sprint.md\nmedicion: mediciones/issues-gitlab.md\n'
        'formula: suma\nejemplos:\n  - id: ej1\n    formula: suma\n    entrada: [2, 3]\n    esperado: 5.0\n---\n'
        '# Throughput\n\nItems completados por sprint. Ejemplo sintético.\n', encoding="utf-8")
    append_log(repo, "- 2026-12-08 — Alta de KPI throughput.")
    commit(repo, "Alta de KPI throughput")
    return "feature/alta-throughput"


def change_modificacion(repo):
    git(repo, "checkout", "-b", "feature/mod-velocidad", "develop")
    p = repo / "kpi" / "velocidad.md"
    p.write_text(p.read_text(encoding="utf-8").replace(
        "Suma de puntos completados en el sprint.",
        "Suma de puntos completados en el sprint, sin incluir Bugs."), encoding="utf-8")
    append_log(repo, "- 2026-12-08 — Modificación de descripción de velocidad.")
    commit(repo, "Modificación de velocidad")
    return "feature/mod-velocidad"


def change_retirada(repo):
    git(repo, "checkout", "-b", "feature/retirada-defectos", "develop")
    (repo / "kpi" / "defectos-bugs.md").write_text(
        '---\ntype: kpi\nid: defectos-bugs\nnombre: Defectos (Bugs)\nunidad: defectos\n'
        'objetivo: objetivos/entrega-sprint.md\nmedicion: mediciones/issues-gitlab.md\n'
        'formula: suma\nejemplos:\n  - id: ej1\n    formula: suma\n    entrada: [1, 1]\n    esperado: 2.0\n---\n'
        '# Defectos (Bugs)\n\nSustituto de defectos escapados.\n', encoding="utf-8")
    p = repo / "kpi" / "defectos-escapados.md"
    txt = p.read_text(encoding="utf-8").replace("---\ntype: kpi", "---\ntype: kpi\nstatus: deprecated\nsuperseded_by: kpi/defectos-bugs.md", 1)
    p.write_text(txt, encoding="utf-8")
    append_log(repo, "- 2026-12-08 — Retirada de defectos-escapados; sustituido por defectos-bugs.")
    commit(repo, "Retirada de defectos-escapados")
    return "feature/retirada-defectos"


def run():
    cambios = [("alta", change_alta), ("modificacion", change_modificacion), ("retirada", change_retirada)]
    results = {"casos": [], "limitacion": "merges locales; sin MR de GitLab ni aprobaciones reales"}
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "central"
        shutil.copytree(KB, repo)
        git(repo, "init", "-b", "main")
        commit(repo, "Carga inicial de la KB de ejemplo")
        git(repo, "branch", "release")
        git(repo, "branch", "develop")
        for nombre, fn in cambios:
            caso = {"cambio": nombre, "pasos": {}, "ok": False, "errores": []}
            try:
                branch = fn(repo)
                git(repo, "checkout", "develop")
                promote(repo, branch)
                caso["pasos"]["merge_develop_release_main"] = "ok"
                git(repo, "checkout", "main")
                clave = {"alta": "throughput", "modificacion": "velocidad", "retirada": "defectos-escapados"}[nombre]
                entrada = clave in (repo / "log.md").read_text(encoding="utf-8")
                caso["pasos"]["entrada_log"] = "ok" if entrada else "falta"
                errs = verify(repo)
                caso["pasos"]["validador_main"] = "ok" if not errs else "errores"
                caso["errores"] = errs[:3]
                caso["ok"] = (not errs) and entrada
            except Exception as e:  # noqa: BLE001 - el fallo del flujo es el resultado
                caso["errores"].append(str(e))
            results["casos"].append(caso)
        results["resumen"] = {"cambios": len(results["casos"]),
                              "completados": sum(1 for c in results["casos"] if c["ok"]),
                              "umbral_H3": "3 de 3",
                              "H3_cumplida": all(c["ok"] for c in results["casos"]) and len(results["casos"]) == 3}
        results["historial_main"] = git(repo, "log", "--oneline", "main").stdout.strip().splitlines()
    out = ROOT / "results" / "e3.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results["resumen"], ensure_ascii=False))


if __name__ == "__main__":
    run()
