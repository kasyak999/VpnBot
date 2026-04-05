from typing import Optional
from pydantic import BaseModel, ConfigDict
from datetime import datetime


class VpnCreate(BaseModel):
    user_id: int

    model_config = ConfigDict(extra='forbid')


class VpnDB(BaseModel):
    user_id: int
    created_at: datetime
    expires: datetime
