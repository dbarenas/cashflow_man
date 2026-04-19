from typing import Any, Dict, List
from cashflow_os.domains.d4_intelligence.deterministic import DeterministicAdapter
from cashflow_os.domains.d4_intelligence.code_as_prompt import LLMAdapter

class IntelligenceDispatcher:
    """
    Entrypoint for Domain 4.
    Decides whether to route the pipeline state analysis through basic logical rules (Deterministic) 
    or through contextual LLM analysis (Code-as-Prompt) based on a configuration flag or confidence.
    """
    def __init__(self):
        self.deterministic_adapter = DeterministicAdapter()
        self.llm_adapter = LLMAdapter()

    def process(self, pipeline_state: Dict[str, Any], execute_llm_mode: bool = True) -> Dict[str, List[Dict[str, Any]]]:
        if not execute_llm_mode:
            print("Routing to Deterministic Python Port (D4)...")
            return self.deterministic_adapter.run(pipeline_state)
        
        print("Routing to LLM Intelligence Agent (D4)...")
        return self.llm_adapter.run(pipeline_state)
