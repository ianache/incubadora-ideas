"""Verificador de la KB de KPI (S1): frontmatter, type, enlaces, superseded_by y ejemplos verificables (C10).

Uso: python okf_check.py <raiz_de_la_kb>
Sale con código 1 si hay errores. Solo usa la biblioteca estándar y PyYAML.
"""
import re
import sys
from pathlib import Path

import yaml

RESERVED = {"index.md", "log.md"}
FORMULAS = {
    "media": lambda xs: sum(xs) / len(xs),
    "suma": lambda xs: float(sum(xs)),
    "mediana": lambda xs: sorted(xs)[len(xs) // 2] if len(xs) % 2 else (sorted(xs)[len(xs) // 2 - 1] + sorted(xs)[len(xs) // 2]) / 2,
}
FM = re.compile(r"^---\n(.*?)\n---\n", re.S)


def parse(path: Path):
    text = path.read_text(encoding="utf-8")
    m = FM.match(text)
    if not m:
        raise ValueError("sin frontmatter delimitado por ---")
    data = yaml.safe_load(m.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter no es un mapa")
    return data


def compute(example: dict):
    """Calcula el valor de un ejemplo según su fórmula declarada."""
    f = example["formula"]
    xs = example["entrada"]
    if f in FORMULAS:
        return FORMULAS[f](xs)
    if f == "porcentaje_en_plazo":
        umbral = example["umbral"]
        return 100.0 * sum(1 for x in xs if x <= umbral) / len(xs)
    if f == "ratio":
        num, den = example["entrada"]  # dos listas: completado y comprometido
        return 100.0 * sum(num) / sum(den)
    raise ValueError("fórmula desconocida: " + str(f))


def check_kb(root: Path):
    errors = []
    docs = [p for p in root.rglob("*.md") if p.name not in RESERVED]
    ids = {p.relative_to(root).as_posix() for p in docs}
    for path in sorted(docs):
        rel = path.relative_to(root).as_posix()
        try:
            fm = parse(path)
        except ValueError as e:
            errors.append(f"{rel}: {e}")
            continue
        if "type" not in fm:
            errors.append(f"{rel}: falta 'type'")
        for key in ("objetivo", "medicion"):
            if key in fm and fm[key] not in ids:
                errors.append(f"{rel}: enlace roto {key}={fm[key]}")
        if fm.get("status") == "deprecated":
            sup = fm.get("superseded_by")
            if not sup or sup not in ids:
                errors.append(f"{rel}: deprecated sin superseded_by válido")
        for ex in fm.get("ejemplos", []) or []:
            try:
                got = compute(ex)
            except Exception as e:  # noqa: BLE001 - se reporta como error de ejemplo
                errors.append(f"{rel}: ejemplo no calculable: {e}")
                continue
            if abs(got - float(ex["esperado"])) > 1e-6:
                errors.append(f"{rel}: ejemplo {ex.get('id')} esperado={ex['esperado']} calculado={got:.4f}")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    errs = check_kb(Path(sys.argv[1]))
    for e in errs:
        print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(es)")
    sys.exit(1 if errs else 0)
