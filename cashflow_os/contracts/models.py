from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field
import datetime

class CFEntry(BaseModel):
    """
    Canonical contract for Cash Flow OS.
    Every domain after D2 expects this precise structure regardless of input source.
    """
    model_config = ConfigDict(extra="forbid")

    amount: float = Field(..., description="Absolute monetary value.")
    direction: Literal["inflow", "outflow"] = Field(..., description="Direction of movement.")
    category: str = Field(..., description="Financial categorization (e.g. accounts_receivable, utilities, payroll, etc.)")
    date: datetime.date = Field(..., description="ISO formated execution date for the cash movement (YYYY-MM-DD).")
    counterpart: str = Field(..., description="Third party associated with the transaction (Client, Supplier, etc.)")
    
    # Metadata for traceability
    source_type: str = Field(..., description="Source origin: e.g. csv, invoice_pdf, email, webhook.")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score of parsing, 1.0 for deterministic, [0.0-1.0] for LLM.")
    execution_mode: Literal["python_port", "llm_prompt"] = Field(..., description="Execution path used to generate this entry.")
    raw_reference: Optional[str] = Field(None, description="Original reference snippet or id (e.g., INV-AT-2081)")
