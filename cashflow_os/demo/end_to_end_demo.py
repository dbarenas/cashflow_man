import json
from pprint import pprint

# Import Dispatchers
from cashflow_os.domains.d2_normalization.dispatcher import NormalizationDispatcher
from cashflow_os.domains.d4_intelligence.dispatcher import IntelligenceDispatcher

def print_header(title: str):
    print(f"\n{'-'*60}")
    print(f"🔹 {title.upper()}")
    print(f"{'-'*60}")

def run_demo():
    print_header("Cash Flow OS - Pipeline Demo")
    
    # --- DOMAIN 1: INGESTION (Mock) ---
    print_header("D1: Ingestion")
    raw_email = (
        "Hola equipo de finanzas, por favor registrar la factura urgente "
        "INV-AT-2081 de Atlas Manufacturing por €180,000. Debe pagarse el 18 de Abril de 2026."
    )
    print(f"[Input Raw Text] -> \n'{raw_email}'")
    print("\n[Action] D1 determines this is a financial event and extracts context. Passing to D2...")

    # --- DOMAIN 2: NORMALIZATION ---
    print_header("D2: Normalization (Code-as-Prompt)")
    d2_dispatcher = NormalizationDispatcher()
    
    # We pass the unstructured text directly to D2.
    # D2 will automatically route it to the LLM Adapter because it's unstructured.
    cf_entry = d2_dispatcher.process(raw_email)
    
    print("\n[Success] D2 generated the Canonical CFEntry:")
    cf_dict = cf_entry.model_dump()
    # Format date for printing cleanly
    cf_dict["date"] = str(cf_dict["date"])
    print(json.dumps(cf_dict, indent=2))

    # --- DOMAIN 3: ENGINE (Mock) ---
    print_header("D3: Engine (Simulations)")
    print("[Action] Injecting CFEntry into historical pipeline and simulating liquidity...")
    
    # Mocking D3 output using the newly parsed entry and some historic entries.
    d3_pipeline_state = {
        "recent_entries": [cf_dict],
        "d3_engine_output": {
            "baseline_runway_days": 24, # Critical, below 30 threshold
            "critical_gaps": [
                {
                    "date": "2026-04-18",
                    "shortfall_amount": 50000.0,
                    "primary_cause": "Concentration of Atlas invoice with expected utilities payroll."
                }
            ],
            "structural_surplus": False
        }
    }
    
    print("\n[Success] D3 Calculated Projection State:")
    print(json.dumps(d3_pipeline_state["d3_engine_output"], indent=2))

    # --- DOMAIN 4: INTELLIGENCE ---
    print_header("D4: Intelligence (Deterministic + LLM Agent)")
    d4_dispatcher = IntelligenceDispatcher()
    
    print("\n1) Testing Deterministic Port (Python Logic):")
    # Will trigger the runway < 30 alert and gaps alert
    alerts_det = d4_dispatcher.process(d3_pipeline_state, execute_llm_mode=False)
    for alert in alerts_det.get("alerts", []):
        print(f"   [{alert['type'].upper()}] {alert['title']} -> {alert['description']}")

    print("\n2) Testing LLM Code-As-Prompt Port (Contextual Insights):")
    # Will trigger the sophisticated mocked LLM analysis
    alerts_llm = d4_dispatcher.process(d3_pipeline_state, execute_llm_mode=True)
    for alert in alerts_llm.get("alerts", []):
        print(f"   [{alert['type'].upper()}] {alert['title']} -> {alert['recommended_action']}")

    # --- DOMAIN 5: VISUALIZATION ---
    print_header("D5: Visualization")
    print("[Action] Payload ready for UI consumption. Dashboard will display Trend Charts and Red Flags.")
    print("\n✅ Demo finished successfully.")

if __name__ == "__main__":
    run_demo()
