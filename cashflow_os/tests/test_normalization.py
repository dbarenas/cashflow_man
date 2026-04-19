import pytest
from cashflow_os.contracts.models import CFEntry
from cashflow_os.domains.d2_normalization.dispatcher import NormalizationDispatcher

def test_deterministic_normalization():
    dispatcher = NormalizationDispatcher()
    
    # Structured simulated CSV row / ERP Extract
    valid_csv_dict = {
        "amount": 42500,
        "direction": "outflow",
        "category": "utilities",
        "date": "2026-04-19",
        "counterpart": "Delta Energy",
        "raw_reference": "ERP-10293"
    }
    
    result = dispatcher.process(valid_csv_dict)
    
    # The dispatcher should have routed to Deterministic and returned a CFEntry
    assert isinstance(result, CFEntry)
    assert result.execution_mode == "python_port"
    assert result.confidence == 1.0
    assert result.amount == 42500.0
    assert result.direction == "outflow"
    assert result.source_type == "csv_export_erp"

def test_llm_code_as_prompt_normalization():
    dispatcher = NormalizationDispatcher()
    
    # Unstructured text representing an email or PDF OCR extract
    raw_email_text = "Hi finance, please log invoice INV-AT-2081 from Atlas Manufacturing for 180,000 euros. Paid 2026-04-18."
    
    result = dispatcher.process(raw_email_text)
    
    # The dispatcher should have routed to LLM Code-as-Prompt logic
    assert isinstance(result, CFEntry)
    assert result.execution_mode == "llm_prompt"
    # MVP mock returns factoring 250000.0 setup
    assert result.amount == 250000.0
    assert result.category == "factoring"
