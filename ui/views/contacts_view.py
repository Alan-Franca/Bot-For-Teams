import customtkinter as ctk
from typing import Callable, List
from domain.entities import Contact
from use_cases.contact_service import ContactService

class ContactsView(ctk.CTkFrame):
    def __init__(self, master, contact_service: ContactService, **kwargs):
        super().__init__(master, **kwargs)
        self.contact_service = contact_service

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Title
        self.title_label = ctk.CTkLabel(self, text="Select Contacts", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # Scrollable Frame for List
        self.scrollable_frame = ctk.CTkScrollableFrame(self)
        self.scrollable_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        # Add Contact Input
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)
        self.input_frame.grid_columnconfigure(1, weight=1)
        
        self.name_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Contact Name...")
        self.name_entry.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")

        self.id_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Teams Email / Username...")
        self.id_entry.grid(row=0, column=1, padx=(0, 10), pady=0, sticky="ew")
        
        self.add_btn = ctk.CTkButton(self.input_frame, text="Add", width=80, command=self.add_contact, fg_color="#5D3F6A", hover_color="#7B5C8A")
        self.add_btn.grid(row=0, column=2, padx=0, pady=0)

        self.selected_contacts = set()

        self.load_contacts()

    def add_contact(self):
        name = self.name_entry.get()
        identifier = self.id_entry.get()
        if name and identifier:
            self.contact_service.add_contact(name, identifier)
            self.name_entry.delete(0, 'end')
            self.id_entry.delete(0, 'end')
            self.load_contacts()

    def delete_contact(self, contact_id: int):
        self.contact_service.delete_contact(contact_id)
        if contact_id in self.selected_contacts:
            self.selected_contacts.remove(contact_id)
        self.load_contacts()

    def toggle_selection(self, contact_id: int, var: ctk.BooleanVar):
        if var.get():
            self.selected_contacts.add(contact_id)
        else:
            if contact_id in self.selected_contacts:
                self.selected_contacts.remove(contact_id)

    def load_contacts(self):
        # Clear existing
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        contacts = self.contact_service.get_all_contacts()
        for idx, contact in enumerate(contacts):
            row_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="#2A2A2A")
            row_frame.grid(row=idx, column=0, padx=10, pady=5, sticky="ew")
            row_frame.grid_columnconfigure(1, weight=1)
            
            var = ctk.BooleanVar(value=contact.id in self.selected_contacts)
            checkbox = ctk.CTkCheckBox(
                row_frame, text="", variable=var, width=20,
                command=lambda cid=contact.id, v=var: self.toggle_selection(cid, v),
                fg_color="#5D3F6A"
            )
            checkbox.grid(row=0, column=0, padx=10, pady=5)

            lbl = ctk.CTkLabel(row_frame, text=f"{contact.name} ({contact.identifier})", anchor="w", justify="left")
            lbl.grid(row=0, column=1, padx=10, pady=5, sticky="w")
            
            del_btn = ctk.CTkButton(row_frame, text="Del", width=60, fg_color="#8A3F3F", hover_color="#AA5F5F", command=lambda cid=contact.id: self.delete_contact(cid))
            del_btn.grid(row=0, column=2, padx=5, pady=5)

    def get_selected_contacts(self) -> List[Contact]:
        contacts = self.contact_service.get_all_contacts()
        return [c for c in contacts if c.id in self.selected_contacts]
