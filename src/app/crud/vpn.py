from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models import Vpn
from app.crud.base_crud import CRUDBase


class VpnCrud(CRUDBase):
    """CRUD операции для модели Vpn."""


vpn_crud = VpnCrud(Vpn)
