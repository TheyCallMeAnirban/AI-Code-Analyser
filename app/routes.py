from fastapi import APIRouter, HTTPException
from app.schemas import DebugRequest, DebugResponse

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.post("/analyze", response_model=DebugResponse)
async def analyze(request: DebugRequest):
    # Temporary mock response
    return DebugResponse(
        error_type="TypeError",
        probable_cause="Mock: mismatched types",
        explanation="This is a placeholder response. Real AI logic coming soon.",
        fix_suggestion="Convert types appropriately",
        confidence=0.5,
        affected_lines=[1]
    )