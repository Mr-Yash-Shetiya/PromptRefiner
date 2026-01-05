from fastapi import FastAPI, Depends, HTTPException
from app.services.ollama_svc import OllamaService
from app.schemas.transcript import RefineResponse
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

# Simple Health Check
@app.get("/health")
def health_check():
    return {"status": "online", "model": "llama3"}

@app.post("/refine", response_model=RefineResponse)
async def refine_transcript(
    text: str, 
    service: OllamaService = Depends()
):
    try:
        # Call the Ollama Service logic
        context_data = await service.extract_context(text)
        return context_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Engine Error: {str(e)}")