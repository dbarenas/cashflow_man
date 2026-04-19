from typing import Any, Dict, List
from cashflow_os.domains.d4_intelligence.ports import IntelligencePort

class DeterministicAdapter(IntelligencePort):
    """
    Executes structural rule-based intelligence over the pipeline state.
    Calculates rigid algorithmic alerts.
    """

    def run(self, pipeline_state: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
        alerts = []
        d3_output = pipeline_state.get("d3_engine_output", {})
        runway = d3_output.get("baseline_runway_days", 999)
        gaps = d3_output.get("critical_gaps", [])

        # Rule 1: Danger alert if runway < 30
        if runway < 30:
            alerts.append({
                "id": "DET_ALT_001",
                "type": "danger",
                "title": "Alerta de Liquidez Crítica",
                "description": f"El runway proyectado es de {runway} días. Por debajo del umbral seguro de 30 días.",
                "recommended_action": "Restringir pagos no esenciales y acelerar facturación de ciclo de vida."
            })
            
        # Rule 2: Risk alert if mathematical gaps detected
        if len(gaps) > 0:
            alerts.append({
                "id": "DET_ALT_002",
                "type": "warning",
                "title": f"Tensión detectada ({len(gaps)} brechas operativas)",
                "description": "Se detectaron huecos matemáticos en las fechas donde las salidas superan las entradas consolidadas.",
                "recommended_action": "Revisar las salidas concentradas de las próximas 2 semanas."
            })

        return {"alerts": alerts}
