from datetime import datetime
from pydantic import BaseModel, ConfigDict, field_serializer


class VpnCreate(BaseModel):
    user_id: int
    ip: str

    model_config = ConfigDict(extra='forbid')


class VpnDB(BaseModel):
    user_id: int
    created_at: datetime
    expires: datetime

    @field_serializer("created_at", "expires")
    def serialize_dt(self, value: datetime):
        return value.strftime("%d.%m.%Y %H:%M:%S")
