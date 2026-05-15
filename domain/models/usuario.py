from dataclasses import dataclass
from datetime import datetime

@dataclass
class Usuario:
    id: str
    username: str
    email: str
    password_hash: str
    created_at: datetime
