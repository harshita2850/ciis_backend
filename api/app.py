from fastapi import FastAPI
from conglomerate import *
import uvicorn
from conglomerate import conglomerate
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from chatbot import chat
from typing import Optional, List, Dict, Union

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

class AppInitRequest(BaseModel):
    state : str 
    district : str 
    lat: float
    lon: float
    year: int
    members: int
    area: float
    roof_type: str

class ChatRequest(BaseModel):
    message: str
    history: Optional[Union[dict, List[dict]]] = None

@app.post("/api/init")
def app_init(request: AppInitRequest):
    ans = conglomerate(request.state , request.district , request.lat, request.lon, request.year, request.members, request.area, request.roof_type, "aquifer.tif")
    return ans

@app.post("/api/chat")
def app_chat(request: ChatRequest):
    try:
        # Handle different history formats
        history_messages = []
        
        if request.history:
            if isinstance(request.history, dict):
                # If history is a dict with analysis data
                if 'soil' in request.history or 'rainfall' in request.history:
                    context_info = f"""
Previous analysis data for {request.history.get('state', 'N/A')}, {request.history.get('district', 'N/A')}:
- Soil/Aquifer: {request.history.get('soil', 'N/A')}
- Rainfall: {request.history.get('rainfall', 'N/A')} mm
- Slope: {request.history.get('slope', 'N/A')} degrees
- Water Requirements: {request.history.get('water_requirements', 'N/A')} liters
- Water Availability: {request.history.get('water_availability', 'N/A')} liters
- Groundwater Depth: {request.history.get('groundwater', 'N/A')} m
- Site Area: {request.history.get('area', 'N/A')} m²
- Roof Area: {request.history.get('roof_area', 'N/A')} m²
- Roof Type: {request.history.get('roof_type', 'N/A')}
- State: {request.history.get('state', 'N/A')}
- District: {request.history.get('district', 'N/A')}
- Recommended Recharge Type and Analysis: {request.history.get('recharge_type', 'N/A')}
"""
                    history_messages = [
                        {"role": "system", "content": f"Context from previous rainwater harvesting analysis: {context_info}"}
                    ]
                else:
                    # If it's a single message dict
                    history_messages = [request.history]
            elif isinstance(request.history, list):
                # If history is a list of conversation messages
                history_messages = request.history
        
        result = chat(
            question=request.message,
            history=history_messages
        )
        return {
            "success": True,
            "answer": result["answer"],
            "reasoning_steps": result["reasoning_steps"]
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "answer": "Sorry, I encountered an error while processing your question."
        }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)