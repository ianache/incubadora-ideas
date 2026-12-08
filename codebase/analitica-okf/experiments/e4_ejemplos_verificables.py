"""E4 — Ejemplos verificables detectan errores sembrados (C10).

Hipótesis H4: el 100 % de errores sembrados (5 KPI x 3 tipos = 15) son detectados,
y el control sin errores no produce falsos positivos.

Los errores los siembra el mismo equipo que diseñó el validador: sesgo de confirmación posible (ver README).
Escribe results/e4.json.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "tools"))
from okf_check import check_kb  # noqa: E402

KB = ROOT / "kb-central"
KPIS = ["lead-time", "velocidad", "defectos-escapados", "ratio-compromiso", "cumplimiento-sla"]


def seed(text: str, kind: str) -> str:
    if kind == "unidad":  # valor esperado en unidad incorrecta (horas en lugar de días: x24)
        def scale(m):
            return f"esperado: {float(m.group(1)) * 24}"
        return re.sub(r"esperado: ([0-9.]+)", scale, text, count=1)
    if kind == "objetivo":  # enlace de objetivo roto
        return re.sub(r"^objetivo: .*$", "objetivo: objetivos/no-existe.md", text, count=1, flags=re.M)
    if kind == "medicion":  # enlace de medición roto
        return re.sub(r"^medicion: .*$", "medicion: mediciones/no-existe.md", text, count=1, flags=re.M)
    raise ValueError(kind)


def run():
    control = check_kb(KB)
    results = {"control_errores": control, "control_ok": not control, "casos": []}
    for kpi in KPIS:
        for kind in ("unidad", "objetivo", "medicion"):
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / "kb"
                shutil.copytree(KB, work)
                target = work / "kpi" / f"{kpi}.md"
                target.write_text(seed(target.read_text(encoding="utf-8"), kind), encoding="utf-8")
                errs = check_kb(work)
                results["casos"].append({
                    "kpi": kpi,
                    "error_sembrado": kind,
                    "detectado": bool(errs),
                    "mensajes": errs[:3],
                })
    total = len(results["casos"])
    detectados = sum(1 for c in results["casos"] if c["detectado"])
    results["resumen"] = {"sembrados": total, "detectados": detectados,
                          "porcentaje": round(100.0 * detectados / total, 1),
                          "umbral_H4": 100.0, "H4_cumplida": detectados == total and results["control_ok"]}
    out = ROOT / "results" / "e4.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results["resumen"], ensure_ascii=False))
    print("control_ok:", results["control_ok"])


if __name__ == "__main__":
    run()
