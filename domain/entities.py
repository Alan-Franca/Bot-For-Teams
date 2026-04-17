from dataclasses import dataclass
from typing import Optional

@dataclass
class Message:
    id: Optional[int]
    content: str
    
    def validate(self):
        if not self.content or not self.content.strip():
            raise ValueError("Message content cannot be empty.")

@dataclass
class Contact:
    id: Optional[int]
    name: str
    identifier: str # Could be email or username
    
    def validate(self):
        if not self.name or not self.name.strip():
            raise ValueError("Contact name cannot be empty.")
        if not self.identifier or not self.identifier.strip():
            raise ValueError("Contact identifier cannot be empty.")
