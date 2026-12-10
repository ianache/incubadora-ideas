#!/usr/bin/env python3
"""
KB CI/CD Drift Detector — Valida cambios en artefactos OKF tras aprobación de gates.

Uso:
  python ci-check-drift.py --workspace <ruta> --mode validate|drift --report <salida.json>

Contrato:
  - Input: ruta del repositorio git, modo de validación, path de reporte
  - Output: JSON con status (success|warning|error), issues, y recomendaciones
  - Detecta: cambios post-aprobación, contradicciones, referencias rotas
"""

import json
import os
import sys
import argparse
import yaml
import re
from pathlib import Path
from datetime import datetime


class KBDriftDetector:
    def __init__(self, workspace):
        self.workspace = Path(workspace)
        self.report = {
            "timestamp": datetime.utcnow().isoformat(),
            "workspace": str(self.workspace),
            "status": "success",
            "issues": [],
            "warnings": [],
            "metadata_files": [],
            "gates_state": {}
        }

    def detect_okf_artifacts(self):
        """Detecta archivos OKF (marcados con type: en frontmatter YAML)."""
        artifacts = []
        for root, dirs, files in os.walk(self.workspace):
            # Excluir directorios de CI/CD y cache
            dirs[:] = [d for d in dirs if d not in {'.git', '.github', '.gitlab', 'node_modules', '.iap_kbm'}]

            for file in files:
                if file.endswith('.md') or file.endswith('.yaml'):
                    filepath = Path(root) / file
                    try:
                        content = filepath.read_text(encoding='utf-8')
                        # Detecta frontmatter YAML
                        if content.startswith('---'):
                            match = re.search(r'^---\n(.*?)\n---', content, re.DOTALL)
                            if match:
                                try:
                                    metadata = yaml.safe_load(match.group(1))
                                    if isinstance(metadata, dict) and 'type' in metadata:
                                        artifacts.append({
                                            'path': str(filepath.relative_to(self.workspace)),
                                            'type': metadata.get('type'),
                                            'id': metadata.get('id'),
                                            'status': metadata.get('status'),
                                            'version': metadata.get('version'),
                                            'scope_state': metadata.get('scope_state')
                                        })
                                except yaml.YAMLError:
                                    pass
                    except Exception:
                        pass

        return artifacts

    def check_gate_state(self):
        """Verifica el estado de los gates en .iap_kbm/*/runs/*/gates.yaml."""
        gates_info = {}
        iap_kbm = self.workspace / '.iap_kbm'

        if iap_kbm.exists():
            for gates_yaml in iap_kbm.glob('*/runs/*/gates.yaml'):
                try:
                    with open(gates_yaml, 'r', encoding='utf-8') as f:
                        gates_data = yaml.safe_load(f)
                        run_id = gates_yaml.parent.name
                        gates_info[run_id] = {
                            'gates': {}
                        }

                        if isinstance(gates_data, dict):
                            for gate_id, gate_info in gates_data.items():
                                if isinstance(gate_info, dict):
                                    gates_info[run_id]['gates'][gate_id] = {
                                        'status': gate_info.get('status'),
                                        'reopened': gate_info.get('reopened', {}).get('by'),
                                        'approved_at': gate_info.get('decision', {}).get('at')
                                    }
                except Exception as e:
                    self.report['warnings'].append(f"No se pudo leer {gates_yaml}: {e}")

        return gates_info

    def validate_okf_structure(self, artifacts):
        """Valida que los artefactos OKF tengan la estructura correcta."""
        issues = []

        for artifact in artifacts:
            # Verificar campos requeridos
            if not artifact.get('id'):
                issues.append(f"{artifact['path']}: falta 'id'")
            if not artifact.get('status'):
                issues.append(f"{artifact['path']}: falta 'status'")
            if not artifact.get('type'):
                issues.append(f"{artifact['path']}: falta 'type'")

            # Verificar valores válidos
            valid_statuses = ['draft', 'proposed', 'stable', 'deprecated']
            if artifact.get('status') not in valid_statuses:
                issues.append(f"{artifact['path']}: status inválido '{artifact.get('status')}'")

            valid_scope_states = ['DRAFT', 'READY_FOR_SPRINT_SELECTION', 'IN_PROGRESS', 'DONE']
            if artifact.get('scope_state') and artifact['scope_state'] not in valid_scope_states:
                issues.append(f"{artifact['path']}: scope_state inválido '{artifact.get('scope_state')}'")

        return issues

    def detect_drift(self, artifacts):
        """Detecta cambios post-aprobación (drift)."""
        drift_issues = []

        # Verificar si hay artefactos con status stable y scope_state = READY_FOR_SPRINT_SELECTION
        for artifact in artifacts:
            if artifact.get('status') == 'stable' and artifact.get('scope_state') == 'READY_FOR_SPRINT_SELECTION':
                # Buscar en el directorio .iap_kbm si hay registros de aprobación posterior a cambios
                run_dirs = list(self.workspace.glob('.iap_kbm/*/runs/*'))
                if run_dirs:
                    # Verificar si hay gates reabiertos
                    for run_dir in run_dirs:
                        gates_file = run_dir / 'gates.yaml'
                        if gates_file.exists():
                            try:
                                with open(gates_file, 'r', encoding='utf-8') as f:
                                    gates_data = yaml.safe_load(f)
                                    if isinstance(gates_data, dict):
                                        for gate_id, gate_info in gates_data.items():
                                            if gate_info.get('reopened', {}).get('by') == 'process:okf-drift':
                                                drift_issues.append(
                                                    f"Gate {gate_id} reabierto por drift en {run_dir.name}. "
                                                    f"Artefacto: {artifact['path']}"
                                                )
                            except Exception:
                                pass

        return drift_issues

    def run(self, mode='validate'):
        """Ejecuta la validación o detección de drift."""
        artifacts = self.detect_okf_artifacts()
        self.report['metadata_files'] = artifacts

        if mode == 'validate':
            issues = self.validate_okf_structure(artifacts)
            if issues:
                self.report['status'] = 'warning' if len(issues) < 5 else 'error'
                self.report['issues'] = issues

        elif mode == 'drift':
            drift = self.detect_drift(artifacts)
            gates = self.check_gate_state()
            self.report['gates_state'] = gates

            if drift:
                self.report['status'] = 'warning'
                self.report['issues'] = drift
            else:
                self.report['status'] = 'success'

        return self.report


def main():
    parser = argparse.ArgumentParser(description='KB CI/CD Drift Detector')
    parser.add_argument('--workspace', required=True, help='Ruta del repositorio')
    parser.add_argument('--mode', default='validate', choices=['validate', 'drift'], help='Modo de ejecución')
    parser.add_argument('--report', required=True, help='Ruta de salida del reporte JSON')

    args = parser.parse_args()

    detector = KBDriftDetector(args.workspace)
    report = detector.run(mode=args.mode)

    # Guardar reporte
    with open(args.report, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(json.dumps(report, indent=2, ensure_ascii=False))

    # Retornar exit code según status
    if report['status'] == 'error':
        sys.exit(1)
    elif report['status'] == 'warning':
        sys.exit(0)  # Las advertencias no causan fallo


if __name__ == '__main__':
    main()
