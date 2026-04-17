import customtkinter as ctk
from infrastructure.database import initialize_database
from adapters.repositories import MessageRepository, ContactRepository
from use_cases.message_service import MessageService
from use_cases.contact_service import ContactService
from adapters.teams_driver import PywinautoTeamsDriver
from use_cases.bot_service import BotService
from ui.app import TeamsBotApp
from infrastructure.logger import logger

def main():
    logger.footprint("Main", "Initializing database")
    initialize_database()

    message_repo = MessageRepository()
    contact_repo = ContactRepository()

    message_service = MessageService(message_repo)
    contact_service = ContactService(contact_repo)
    
    teams_driver = PywinautoTeamsDriver()
    bot_service = BotService(teams_driver)

    logger.footprint("Main", "Starting UI")
    app = TeamsBotApp(message_service, contact_service, bot_service)
    app.mainloop()

if __name__ == "__main__":
    main()
