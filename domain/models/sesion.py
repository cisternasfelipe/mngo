from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Sesion:
    id: str
    usuario_id: str
    inicio: datetime
    fin: Optional[datetime] = None
