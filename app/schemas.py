from pydantic import BaseModel

class DebugRequest(BaseModel):
    code: str
    error: str

class DebugResponse(BaseModel):
    error_type: str
    probable_cause: str
    explanation: str
    fix_suggestion: str
    confidence: float
    affected_lines: list[int]