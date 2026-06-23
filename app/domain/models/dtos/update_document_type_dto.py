from typing import Optional

from pydantic import BaseModel


class UpdateDocumentTypeDto(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
