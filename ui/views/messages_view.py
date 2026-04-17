import customtkinter as ctk
from typing import Callable, List
from domain.entities import Message
from use_cases.message_service import MessageService

class MessagesView(ctk.CTkFrame):
    def __init__(self, master, message_service: MessageService, **kwargs):
        super().__init__(master, **kwargs)
        self.message_service = message_service

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Title
        self.title_label = ctk.CTkLabel(self, text="Manage Messages", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # Scrollable Frame for List
        self.scrollable_frame = ctk.CTkScrollableFrame(self)
        self.scrollable_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        # Add Message Input
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)
        
        self.msg_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Type a new message...")
        self.msg_entry.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        
        self.add_btn = ctk.CTkButton(self.input_frame, text="Add", width=80, command=self.add_message, fg_color="#5D3F6A", hover_color="#7B5C8A")
        self.add_btn.grid(row=0, column=1, padx=0, pady=0)

        self.load_messages()

    def add_message(self):
        text = self.msg_entry.get()
        if text:
            self.message_service.add_message(text)
            self.msg_entry.delete(0, 'end')
            self.load_messages()

    def delete_message(self, message_id: int):
        self.message_service.delete_message(message_id)
        self.load_messages()

    def edit_message(self, message: Message):
        dialog = ctk.CTkInputDialog(text="Edit Message:", title="Edit")
        # Workaround for pre-filling input dialogue or simply ask a new one
        new_text = dialog.get_input()
        if new_text:
            self.message_service.update_message(message.id, new_text)
            self.load_messages()

    def load_messages(self):
        # Clear existing
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        messages = self.message_service.get_all_messages()
        for idx, msg in enumerate(messages):
            row_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="#2A2A2A")
            row_frame.grid(row=idx, column=0, padx=10, pady=5, sticky="ew")
            row_frame.grid_columnconfigure(0, weight=1)
            
            lbl = ctk.CTkLabel(row_frame, text=msg.content, anchor="w", justify="left", wraplength=400)
            lbl.grid(row=0, column=0, padx=10, pady=5, sticky="w")
            
            edit_btn = ctk.CTkButton(row_frame, text="Edit", width=60, fg_color="#4A4A4A", hover_color="#6A6A6A", command=lambda m=msg: self.edit_message(m))
            edit_btn.grid(row=0, column=1, padx=5, pady=5)
            
            del_btn = ctk.CTkButton(row_frame, text="Del", width=60, fg_color="#8A3F3F", hover_color="#AA5F5F", command=lambda count=msg.id: self.delete_message(count))
            del_btn.grid(row=0, column=2, padx=5, pady=5)
