from abc import ABC, abstractmethod
from typing import Any, Dict, List

class IntelligencePort(ABC):
    """
    D4 Domain interface.
    Given D3 engine outputs and recent transactions,
    it must return a list of actionable Executive Alerts.
    """
    
    @abstractmethod
    def run(self, pipeline_state: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
        """Executes intelligence logic to create alerts."""
        pass
