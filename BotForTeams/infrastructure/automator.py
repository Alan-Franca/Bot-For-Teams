import uiautomation as auto
import time
import logging

class TeamsAutomator:
    def __init__(self):
        self.teams_window = None

    def _bring_teams_to_foreground(self):
        """Finds the Teams window and brings it to the front."""
        
        window = auto.WindowControl(searchDepth=1, Name="Microsoft Teams Classic")
        if not window.Exists(0, 0):
             window = auto.WindowControl(searchDepth=1, SubName="Microsoft Teams")
             
        if not window.Exists(0, 0):
            logging.error("Teams window not found.")
            raise Exception("Teams window not found. Please open Teams and sign in.")
        
        self.teams_window = window
        self.teams_window.SetFocus()
        time.sleep(0.5)

    def send_message(self, recipient: str, message: str):
        """
        Sends a message to a recipient.
        Flow:
        1. Focus Teams.
        2. Press Ctrl+N (New Chat).
        3. Type recipient name.
        4. Select from list (Press Enter or Down+Enter).
        5. Type message.
        6. Press Enter.
        """
        try:
            self._bring_teams_to_foreground()
            
            self.teams_window.SendKeys('{Ctrl}n')
            time.sleep(1)
            
            self.teams_window.SendKeys(recipient)
            time.sleep(1.5) 
            self.teams_window.SendKeys('{Enter}')
            time.sleep(1)
           
            self.teams_window.SendKeys(message)
            time.sleep(0.5)
            
            self.teams_window.SendKeys('{Enter}')
            
            logging.info(f"Message sent to {recipient}")
            
        except Exception as e:
            logging.error(f"Failed to send message to {recipient}: {e}")
            raise e
