from abc import ABC, abstractmethod
from typing import Optional
from domain.models.usuario import Usuario

class IAuthService(ABC):
    @abstractmethod
    def registrar_usuario(self, username: str, email: str, password: str) -> Usuario:
        pass

    @abstractmethod
    def verificar_credenciales(self, email: str, password: str) -> Optional[Usuario]:
        pass
