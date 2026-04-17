import time
from typing import List
from domain.entities import Message, Contact
from infrastructure.logger import logger

class TeamsDriver:
    """Interface to interact with Teams Desktop."""
    def bring_to_front(self):
        raise NotImplementedError

    def search_and_select_contact(self, contact: Contact) -> bool:
        raise NotImplementedError

    def type_and_send_message(self, message: Message):
        raise NotImplementedError

import os
import time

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
            # Using the Windows protocol handler to force Teams to open/focus
            # "msteams:" is for New Teams, "msteams://" is also common.
            # "teams:" is for Classic Teams. We attempt New Teams first.
            try:
                os.startfile("msteams:")
            except Exception:
                # Fallback
                os.startfile("teams:")
                
            # Wait for the OS to run the protocol and animate the window to the front
            time.sleep(3)
            logger.info("Successfully asked OS to bring Teams to foreground.")
            
        except Exception as e:
            logger.error(f"Failed to bring Teams to front via URI protocol: {e}")

    def search_and_select_contact(self, contact: Contact) -> bool:
        logger.footprint("PywinautoTeamsDriver.search_and_select_contact", f"Contact: {contact.name}")
        if not self.send_keys: 
            return False
        
        try:
            # At this point, Teams should be the active foreground window
            # 1. Open New Chat (Ctrl+N)
            self.send_keys('^n') # ^ is Ctrl in pywinauto
            time.sleep(2)
            
            # Type contact name instead of identifier
            for char in contact.name:
                if char in ' +^%~()[]{}':
                    self.send_keys(f'{{{char}}}')
                else:
                    self.send_keys(char)
            
            time.sleep(3) # Wait for cloud search results
            
            # Press Enter to select
            self.send_keys('{ENTER}')
            time.sleep(1) # Give Teams time to select it in the dropdown
            
            # Now we must navigate FROM the "To: " field down to the actual message input box!
            # In Microsoft Teams New Chat, hitting TAB several times moves focus to the chat box.
            # Usually 1 to 3 Tabs depending on the exact Teams version, we'll hit TAB and ENTER to lock it.
            self.send_keys('{TAB}')
            time.sleep(0.5)
            self.send_keys('{TAB}')
            time.sleep(0.5)
            
            # Sometimes an extra Tab is needed to focus the rich text area 
            # (To be safe, we also press Enter which normally focuses the text box if it's highlighted)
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
            # The chat should be focused from the previous steps
            lines = message.content.split('\n')
            for i, line in enumerate(lines):
                for char in line:
                    if char in ' +^%~()[]{}':
                        self.send_keys(f'{{{char}}}', pause=0.01)
                    else:
                        self.send_keys(char, pause=0.01)
                        
                if i < len(lines) - 1:
                    self.send_keys('+{ENTER}') # Shift+Enter in pywinauto
                    
            # Send the message (Ctrl + Enter in Teams)
            self.send_keys('^{ENTER}')
            time.sleep(1.5)
        except Exception as e:
            logger.error(f"Failed typing message: {e}")
