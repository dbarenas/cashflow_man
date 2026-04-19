from typing import Any, Dict
from cashflow_os.contracts.models import CFEntry
from cashflow_os.domains.d2_normalization.deterministic import DeterministicAdapter
from cashflow_os.domains.d2_normalization.code_as_prompt import LLMAdapter

class NormalizationDispatcher:
    """
    Entrypoint for Domain 2.
    Decides whether to route input to the Python Port or the LLM Agent based on data structure.
    """
    def __init__(self):
        self.deterministic_adapter = DeterministicAdapter()
        self.llm_adapter = LLMAdapter()

    def process(self, raw_input: Any) -> CFEntry:
        # If input is a dictionary and has required keys, use Deterministic
        if isinstance(raw_input, dict) and "amount" in raw_input and "date" in raw_input:
            print("Routing to Deterministic Python Port...")
            return self.deterministic_adapter.run(raw_input)
        
        # Fallback to LLM Agent for unstructured text or incomplete dicts
        print("Routing to LLM Code-As-Prompt Agent...")
        # Convert dict to str if needed
        str_input = str(raw_input) if isinstance(raw_input, dict) else raw_input
        return self.llm_adapter.run(str_input)
