from typing import Dict, Any
from cashflow_os.contracts.models import CFEntry
from cashflow_os.domains.d2_normalization.ports import NormalizerPort

class DeterministicAdapter(NormalizerPort):
    """
    Executes standard Python parsing over well-structured input (e.g. valid CSV line or JSON).
    """

    def run(self, raw_data: Dict[str, Any]) -> CFEntry:
        # Standardize expected fields mapped from ERP
        try:
            return CFEntry(
                amount=float(raw_data.get("amount", 0.0)),
                direction=raw_data.get("direction", "outflow"),
                category=raw_data.get("category", "unknown"),
                date=raw_data.get("date"),
                counterpart=raw_data.get("counterpart", "unknown_counterpart"),
                source_type="csv_export_erp",
                confidence=1.0,
                execution_mode="python_port",
                raw_reference=raw_data.get("raw_reference", None)
            )
        except Exception as e:
            raise ValueError(f"DeterministicAdapter Failed to map dictionary: {e}")
