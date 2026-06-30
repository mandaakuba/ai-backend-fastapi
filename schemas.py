from pydantic import BaseModel, ConfigDict

class LogCreate(BaseModel):
    model_name: str
    accuracy: str

class LogResponse(BaseModel):
    id: int
    model_name: str
    accuracy: str
    model_config = ConfigDict(from_attributes=True)

class AIRequest(BaseModel):
    pertanyaan: str