from abc import ABC, abstractmethod
from typing import Optional

class IIAService(ABC):
    @abstractmethod
    def pedir_ayuda(self, consulta_usuario: str, contexto_ejercicio: str) -> str:
        pass
