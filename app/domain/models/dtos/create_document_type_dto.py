from pydantic import BaseModel


class CreateDocumentTypeDto(BaseModel):
    code: str
    name: str
    description: str | None = None
