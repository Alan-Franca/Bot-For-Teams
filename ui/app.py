import customtkinter as ctk
from ui.views.messages_view import MessagesView
from ui.views.contacts_view import ContactsView
from use_cases.message_service import MessageService
from use_cases.contact_service import ContactService
from use_cases.bot_service import BotService
from infrastructure.logger import logger
import threading

class TeamsBotApp(ctk.CTk):
    def __init__(self, message_service: MessageService, contact_service: ContactService, bot_service: BotService):
        super().__init__()
        
        self.message_service = message_service
        self.contact_service = contact_service
        self.bot_service = bot_service

        self.title("Teams Automation Bot")
        self.geometry("800x600")
        
        # Set Dark Theme (black, dark gray, purple)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue") # We will override specific colors for purple accents

        # Grid Layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Navigation Bar
        self.nav_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#1E1E1E", width=200)
        self.nav_frame.grid(row=0, column=0, sticky="nsew")
        self.nav_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.nav_frame, text="Bot Teams", font=ctk.CTkFont(size=24, weight="bold"), text_color="#A47BC4")
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 30))

        self.btn_messages = ctk.CTkButton(self.nav_frame, text="Messages", fg_color="transparent", text_color=("gray10", "gray90"), hover_color="#333333", anchor="w", command=self.show_messages)
        self.btn_messages.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.btn_contacts = ctk.CTkButton(self.nav_frame, text="Contacts", fg_color="transparent", text_color=("gray10", "gray90"), hover_color="#333333", anchor="w", command=self.show_contacts)
        self.btn_contacts.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # Start Bot Button at Bottom
        self.btn_start = ctk.CTkButton(self.nav_frame, text="START BOT", command=self.start_bot, fg_color="#5D3F6A", hover_color="#7B5C8A", font=ctk.CTkFont(weight="bold"))
        self.btn_start.grid(row=4, column=0, padx=20, pady=20, sticky="s")
        
        # Views
        self.messages_view = MessagesView(self, message_service, fg_color="#121212")
        self.contacts_view = ContactsView(self, contact_service, fg_color="#121212")

        # Initial View
        self.current_view = None
        self.show_messages()

    def show_messages(self):
        if self.current_view:
            self.current_view.grid_forget()
        self.messages_view.grid(row=0, column=1, sticky="nsew")
        self.current_view = self.messages_view
        
        self.btn_messages.configure(fg_color="#333333")
        self.btn_contacts.configure(fg_color="transparent")

    def show_contacts(self):
        if self.current_view:
            self.current_view.grid_forget()
        self.contacts_view.grid(row=0, column=1, sticky="nsew")
        self.current_view = self.contacts_view

        self.btn_messages.configure(fg_color="transparent")
        self.btn_contacts.configure(fg_color="#333333")

    def start_bot(self):
        selected_contacts = self.contacts_view.get_selected_contacts()
        if not selected_contacts:
            logger.warning("Tried to start bot but no contacts selected.")
            # Dialog show warning
            return
            
        messages = self.message_service.get_all_messages()
        if not messages:
            logger.warning("Tried to start but there are no messages to send.")
            return

        logger.info("Starting bot execution.")
        # Run bot in separate thread to prevent UI freezing
        thread = threading.Thread(target=self.bot_service.run_automation, args=(messages, selected_contacts))
        thread.start()
