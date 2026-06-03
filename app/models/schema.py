from pydantic import BaseModel

class FenResponse(BaseModel):
    fen: str