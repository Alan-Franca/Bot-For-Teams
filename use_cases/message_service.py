from typing import List
from domain.entities import Message
from adapters.repositories import MessageRepository
from infrastructure.logger import logger


class MessageService:
    def __init__(self, repository: MessageRepository):
        self.repository = repository

    def add_message(self, content: str) -> Message:
        logger.footprint("MessageService.add_message")
        msg = Message(id=None, content=content)
        msg.validate()
        return self.repository.create(msg)

    def get_all_messages(self) -> List[Message]:
        logger.footprint("MessageService.get_all_messages")
        return self.repository.get_all()

    def update_message(self, message_id: int, new_content: str) -> bool:
        logger.footprint("MessageService.update_message", f"ID: {message_id}")
        msg = Message(id=message_id, content=new_content)
        msg.validate()
        return self.repository.update(msg)

    def delete_message(self, message_id: int) -> bool:
        logger.footprint("MessageService.delete_message", f"ID: {message_id}")
        return self.repository.delete(message_id)
