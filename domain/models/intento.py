from dataclasses import dataclass
from datetime import datetime

@dataclass
class Intento:
    id: str
    sesion_id: str
    ejercicio_id: str
    query: str
    resultado: str
    timestamp: datetime
