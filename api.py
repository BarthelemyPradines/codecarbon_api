import requests
from dataclasses import asdict
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from codecarbon import EmissionsTracker

# FastAPI app
app = FastAPI()

# Global tracker
tracker = None


class RequestPayload(BaseModel):
    model: str
    prompt: str


@app.post("/generate")
def generate_text(request: RequestPayload):
    """
    Dummy endpoint for generating text (replace with your own logic).
    """
    # Example placeholder response
    return {"response": f"Generated text for model '{request.model}' with prompt '{request.prompt}'"}


@app.post("/start-tracker")
def start_tracker():
    """
    Starts the CodeCarbon emissions tracker.
    """
    global tracker
    if tracker is not None:
        raise HTTPException(status_code=400, detail="Tracker is already running.")

    tracker = EmissionsTracker()
    tracker.start()

    return {"status": "Tracker started"}


@app.post("/stop-tracker")
def stop_tracker():
    """
    Stops the CodeCarbon tracker and returns emissions data.
    """
    global tracker
    if tracker is None:
        raise HTTPException(status_code=400, detail="No tracker is running.")

    tracker.stop()
    emissions_data = asdict(tracker.final_emissions_data)
    tracker = None  # Reset so we can start again later

    return {"status": "Tracker stopped", "emissions": emissions_data}
