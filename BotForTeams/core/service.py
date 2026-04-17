from typing import List
from core.model import Message
from infrastructure.repository import MessageRepository

class MessageService:
    def __init__(self, repository: MessageRepository):
        self.repository = repository

    def schedule_message(self, content: str, recipients: List[str], scheduled_time: str) -> Message:
        message = Message(content=content, recipients=recipients, scheduled_time=scheduled_time)
        self.repository.save(message)
        return message

    def get_all_messages(self) -> List[Message]:
        return self.repository.get_all()

    def get_pending_due_messages(self) -> List[Message]:
        pending = self.repository.get_pending()
        return [msg for msg in pending if msg.is_due()]

    def mark_sent(self, message_id: str):
        self.repository.update_status(message_id, "SENT")

    def mark_failed(self, message_id: str):
        self.repository.update_status(message_id, "FAILED")
        
    def delete_message(self, message_id: str):
        self.repository.delete(message_id)
