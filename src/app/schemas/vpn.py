from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, field_serializer
from ipaddress import IPv4Address
from zoneinfo import ZoneInfo


class VpnCreate(BaseModel):
    user_id: int
    ip: str
    private_key: str
    public_key: str

    model_config = ConfigDict(extra='forbid')


class VpnDB(BaseModel):
    user_id: int
    expires: datetime
    ip: IPv4Address
    private_key: str
    public_key: str

    @field_serializer("expires")
    def serialize_dt(self, value: datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        date = value.astimezone(ZoneInfo("Europe/Moscow"))
        return date.strftime("%d.%m.%Y %H:%M:%S %Z")
