import json
from pathlib import Path
from typing import Any, Dict, List
from cashflow_os.domains.d4_intelligence.ports import IntelligencePort

class LLMAdapter(IntelligencePort):
    """
    Executes the D4 LLM prompt to generate rich, contextual, executive alerts.
    For this MVP, it mocks the LLM output but maps exactly to intelligence_v1.md.
    """

    def __init__(self, prompt_version: str = "intelligence_v1.md"):
        self.prompt_version = prompt_version
        self.prompt_path = Path(__file__).parent.parent.parent / "prompts" / prompt_version

    def _get_prompt(self) -> str:
        with open(self.prompt_path, "r") as f:
            return f.read()

    def run(self, pipeline_state: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
        system_prompt = self._get_prompt()
        
        # In a real integration:
        # payload_str = json.dumps(pipeline_state)
        # response = llm_client.chat.completions.create(
        #     model="gpt-4o",
        #     messages=[
        #         {"role": "system", "content": system_prompt},
        #         {"role": "user", "content": payload_str}
        #     ]
        # )
        
        # MVP Mock based on the Prompt schema example
        mock_alert = {
            "id": "ALT_001",
            "type": "danger",
            "title": "Concentración de pagos a proveedor crítico",
            "description": "Tres salidas agregadas en la misma semana por €240k de Delta Energy y Ferro Supply coinciden con un valle de cobros antes del día 18.",
            "recommended_action": "Evaluar reprogramación parcial de 15 días con Ferro Supply o descontar factura de Atlas."
        }
        
        mock_opportunity = {
            "id": "ALT_OPP_001",
            "type": "opportunity",
            "title": "Palanca de Pronto Pago",
            "description": "El saldo operativo permite anticipar pago con descuento comercial del 2% negociado previamente.",
            "recommended_action": "Activar early payment para optimización del yield."
        }
        
        return {"alerts": [mock_alert, mock_opportunity]}
