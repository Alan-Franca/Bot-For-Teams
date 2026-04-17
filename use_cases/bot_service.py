from typing import List
from domain.entities import Message, Contact
from adapters.teams_driver import TeamsDriver
from infrastructure.logger import logger
import pythoncom

class BotService:
    def __init__(self, driver: TeamsDriver):
        self.driver = driver

    def run_automation(self, messages: List[Message], contacts: List[Contact]):
        logger.footprint("BotService.run_automation", f"Starting bot for {len(contacts)} contacts and {len(messages)} messages.")
        
        # Initialize COM for the thread to allow uiautomation to work
        pythoncom.CoInitialize()
        try:
            self.driver.bring_to_front()
            
            for contact in contacts:
                logger.info(f"Processing contact: {contact.name}")
                success = self.driver.search_and_select_contact(contact)
                
                if success:
                    for msg in messages:
                        self.driver.type_and_send_message(msg)
                else:
                    logger.warning(f"Failed to find or select contact: {contact.name}")
                    
            logger.footprint("BotService.run_automation", "Finished execution successfully.")
        except Exception as e:
            logger.error(f"Error during bot execution: {str(e)}")
        finally:
            pythoncom.CoUninitialize()

