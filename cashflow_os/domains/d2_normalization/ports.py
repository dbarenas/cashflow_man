from abc import ABC, abstractmethod
from typing import Any, Dict
from cashflow_os.contracts.models import CFEntry

class NormalizerPort(ABC):
    """
    D2 Domain interface.
    Given raw input data (structured dict or unstructured string),
    it must return a valid CFEntry model.
    """
    
    @abstractmethod
    def run(self, raw_data: Any) -> CFEntry:
        """Executes the normalization to create a canonical CFEntry."""
        pass
