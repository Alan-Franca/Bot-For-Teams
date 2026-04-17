import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class Message:
    content: str
    recipients: List[str]
    scheduled_time: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: str = "PENDING" 

    def is_due(self) -> bool:
        if self.status != "PENDING":
            return False
        
        try:
            scheduled_dt = datetime.strptime(self.scheduled_time, "%Y-%m-%d %H:%M")
            return datetime.now() >= scheduled_dt
        except ValueError:
            return False
