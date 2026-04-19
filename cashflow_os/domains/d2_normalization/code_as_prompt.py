import json
from pathlib import Path
from cashflow_os.contracts.models import CFEntry
from cashflow_os.domains.d2_normalization.ports import NormalizerPort

class LLMAdapter(NormalizerPort):
    """
    Executes an LLM prompt to parse unstructured data into a CFEntry.
    For this MVP, it uses a mocked response simulating a successful LLM output.
    """

    def __init__(self, prompt_version: str = "normalizer_v1.md"):
        self.prompt_version = prompt_version
        self.prompt_path = Path(__file__).parent.parent.parent / "prompts" / prompt_version

    def _get_prompt(self) -> str:
        with open(self.prompt_path, "r") as f:
            return f.read()

    def run(self, raw_data: str) -> CFEntry:
        # 1. Load the prompt
        system_prompt = self._get_prompt()
        
        # 2. In a real scenario, we'd call OpenAI/Gemini here:
        # response = llm_client.chat.completions.create(
        #     model="gpt-4o",
        #     messages=[
        #         {"role": "system", "content": system_prompt},
        #         {"role": "user", "content": f"TEXT_INPUT:\n{raw_data}"}
        #     ]
        # )
        # json_str = response.choices[0].message.content
        
        # --- Mocked LLM execution for MVP ---
        # Simulating the LLM correctly parsing based on the normalizer_v1.md rules
        mock_llm_json = {
            "amount": 250000.0,
            "direction": "inflow",
            "category": "factoring",
            "date": "2026-04-24",
            "counterpart": "Banco Regional",
            "raw_reference": "CTR-BR-990"
        }
        
        # 3. Add telemetry/metadata
        mock_llm_json["source_type"] = "contract_pdf"
        mock_llm_json["confidence"] = 0.93
        mock_llm_json["execution_mode"] = "llm_prompt"
        
        return CFEntry(**mock_llm_json)
