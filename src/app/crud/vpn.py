from app.models import Vpn
from app.crud.base_crud import CRUDBase


class VpnCrud(CRUDBase):
    """CRUD операции для модели Vpn."""


vpn_crud = VpnCrud(Vpn)
