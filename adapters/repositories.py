from typing import List, Optional
from domain.entities import Message, Contact
from infrastructure.database import MessageModel, ContactModel
from infrastructure.logger import logger

class MessageRepository:
    def create(self, message: Message) -> Message:
        logger.footprint("MessageRepository.create", f"Creating message")
        model = MessageModel.create(content=message.content)
        message.id = model.id
        return message

    def get_all(self) -> List[Message]:
        logger.footprint("MessageRepository.get_all")
        models = MessageModel.select()
        return [Message(id=m.id, content=m.content) for m in models]

    def update(self, message: Message) -> bool:
        logger.footprint("MessageRepository.update", f"ID: {message.id}")
        query = MessageModel.update(content=message.content).where(MessageModel.id == message.id)
        return query.execute() > 0

    def delete(self, message_id: int) -> bool:
        logger.footprint("MessageRepository.delete", f"ID: {message_id}")
        query = MessageModel.delete().where(MessageModel.id == message_id)
        return query.execute() > 0


class ContactRepository:
    def create(self, contact: Contact) -> Contact:
        logger.footprint("ContactRepository.create", f"Creating contact: {contact.name}")
        model = ContactModel.create(name=contact.name, identifier=contact.identifier)
        contact.id = model.id
        return contact

    def get_all(self) -> List[Contact]:
        logger.footprint("ContactRepository.get_all")
        models = ContactModel.select()
        return [Contact(id=m.id, name=m.name, identifier=m.identifier) for m in models]

    def delete(self, contact_id: int) -> bool:
        logger.footprint("ContactRepository.delete", f"ID: {contact_id}")
        query = ContactModel.delete().where(ContactModel.id == contact_id)
        return query.execute() > 0
