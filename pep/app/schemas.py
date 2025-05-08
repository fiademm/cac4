from pydantic import BaseModel
from typing import Dict, Any

class AccessRequest(BaseModel):
    subject: Dict[str, Any]
    resource: Dict[str, Any]
    action: str
    context: Dict[str, Any]
