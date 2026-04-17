from typing import List
from domain.entities import Contact
from adapters.repositories import ContactRepository
from infrastructure.logger import logger
from infrastructure.security import SecurityUtil

class ContactService:
    def __init__(self, repository: ContactRepository):
        self.repository = repository

    def add_contact(self, name: str, identifier: str) -> Contact:
        """Adds a contact, encrypting the identifier (e.g., email or Teams alias) for security."""
        logger.footprint("ContactService.add_contact", f"Name: {name}")
        encrypted_id = SecurityUtil.encrypt(identifier)
        contact = Contact(id=None, name=name, identifier=encrypted_id)
        contact.validate()
        return self.repository.create(contact)

    def get_all_contacts(self) -> List[Contact]:
        logger.footprint("ContactService.get_all_contacts")
        contacts = self.repository.get_all()
        # Decrypt identifiers before passing to the higher layers (or keep them encrypted if that's preferred in UI, but usually you want to see them)
        for c in contacts:
            try:
                c.identifier = SecurityUtil.decrypt(c.identifier)
            except Exception as e:
                logger.error(f"Failed to decrypt identifier for contact {c.name}: {e}")
        return contacts

    def delete_contact(self, contact_id: int) -> bool:
        logger.footprint("ContactService.delete_contact", f"ID: {contact_id}")
        return self.repository.delete(contact_id)
