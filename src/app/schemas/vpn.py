from datetime import datetime
from pydantic import BaseModel, ConfigDict, field_serializer
from ipaddress import IPv4Address


class VpnCreate(BaseModel):
    user_id: int
    ip: str
    private_key: str
    public_key: str

    model_config = ConfigDict(extra='forbid')


class VpnDB(BaseModel):
    user_id: int
    created_at: datetime
    expires: datetime
    ip: IPv4Address
    private_key: str
    public_key: str

    @field_serializer("created_at", "expires")
    def serialize_dt(self, value: datetime):
        return value.strftime("%d.%m.%Y %H:%M:%S")
