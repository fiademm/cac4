from pydantic import BaseModel

class UserAttributes(BaseModel):
    user_id: str
    role: str
    device_trusted: bool
    department: str
    environment_time: str  # ISO-8601 timestamp