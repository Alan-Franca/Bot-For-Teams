import os
import time
from domain.entities import Message, Contact
from infrastructure.logger import logger


class TeamsDriver:
    def bring_to_front(self):
        raise NotImplementedError

    def search_and_select_contact(self, contact: Contact) -> bool:
        raise NotImplementedError

    def type_and_send_message(self, message: Message):
        raise NotImplementedError


class PywinautoTeamsDriver(TeamsDriver):
    def __init__(self):
        try:
            from pywinauto.keyboard import send_keys
            self.send_keys = send_keys
        except ImportError:
            self.send_keys = None
            logger.error("pywinauto library is not installed.")

    def bring_to_front(self):
        logger.footprint("PywinautoTeamsDriver.bring_to_front")
        if not self.send_keys:
            return
        try:
            try:
                os.startfile("msteams:")
            except Exception:
                os.startfile("teams:")
            time.sleep(3)
            logger.info("Successfully asked OS to bring Teams to foreground.")
        except Exception as e:
            logger.error(f"Failed to bring Teams to front via URI protocol: {e}")

    def search_and_select_contact(self, contact: Contact) -> bool:
        logger.footprint("PywinautoTeamsDriver.search_and_select_contact", f"Contact: {contact.name}")
        if not self.send_keys:
            return False
        try:
            self.send_keys('^n')
            time.sleep(2)
            for char in contact.name:
                if char in ' +^%~()[]{}':
                    self.send_keys(f'{{{char}}}')
                else:
                    self.send_keys(char)
            time.sleep(3)
            self.send_keys('{ENTER}')
            time.sleep(1)
            self.send_keys('{TAB}')
            time.sleep(0.5)
            self.send_keys('{TAB}')
            time.sleep(0.5)
            self.send_keys('{ENTER}')
            time.sleep(1.5)
            return True
        except Exception as e:
            logger.error(f"Fail searching contact: {e}")
            return False

    def type_and_send_message(self, message: Message):
        logger.footprint("PywinautoTeamsDriver.type_and_send_message")
        if not self.send_keys:
            return
        try:
            lines = message.content.split('\n')
            for i, line in enumerate(lines):
                for char in line:
                    if char in ' +^%~()[]{}':
                        self.send_keys(f'{{{char}}}', pause=0.01)
                    else:
                        self.send_keys(char, pause=0.01)
                if i < len(lines) - 1:
                    self.send_keys('+{ENTER}')
            self.send_keys('^{ENTER}')
            time.sleep(1.5)
        except Exception as e:
            logger.error(f"Failed typing message: {e}")
