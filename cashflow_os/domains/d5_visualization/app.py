from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
import json

from cashflow_os.domains.d2_normalization.dispatcher import NormalizationDispatcher

app = FastAPI(title="Cash Flow OS")

# Mount static files to serve the HTML
static_dir = Path(__file__).parent.parent.parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")

dispatcher = NormalizationDispatcher()

class NormalizeRequest(BaseModel):
    data: str | dict

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open(static_dir / "index.html", "r", encoding="utf-8") as f:
         return f.read()

@app.post("/api/normalize")
async def api_normalize(request: NormalizeRequest):
    """
    Endpoint mapping to D2 Normalization Domain.
    Receives either raw text or structured json and returns a CFEntry.
    """
    raw_data = request.data
    
    # Try to parse string as json to simulate API inputs
    if isinstance(raw_data, str):
        try:
            parsed = json.loads(raw_data)
            raw_data = parsed
        except json.JSONDecodeError:
            pass # Keep as string for LLM

    # Process via Hexagonal D2 Dispatcher
    cf_entry = dispatcher.process(raw_data)
    
    return cf_entry.model_dump()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
