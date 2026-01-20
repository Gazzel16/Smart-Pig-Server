from pydantic import BaseModel

class RelayUpdate(BaseModel):
    is_on: bool
