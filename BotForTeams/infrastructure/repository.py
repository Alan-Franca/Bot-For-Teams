import json
import os
from typing import List, Optional
from core.model import Message

class MessageRepository:
    def save(self, message: Message):
        raise NotImplementedError
    
    def get_all(self) -> List[Message]:
        raise NotImplementedError
    
    def get_pending(self) -> List[Message]:
        raise NotImplementedError
    
    def delete(self, message_id: str):
        raise NotImplementedError
    
    def update_status(self, message_id: str, status: str):
        raise NotImplementedError

class FileRepository(MessageRepository):
    def __init__(self, file_path="data.json"):
        self.file_path = file_path
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _load_data(self) -> List[dict]:
        with open(self.file_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def _save_data(self, data: List[dict]):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def save(self, message: Message):
        data = self._load_data()
        existing_index = next((index for (index, d) in enumerate(data) if d["id"] == message.id), None)
        
        msg_dict = {
            "id": message.id,
            "content": message.content,
            "recipients": message.recipients,
            "scheduled_time": message.scheduled_time,
            "status": message.status
        }
        
        if existing_index is not None:
            data[existing_index] = msg_dict
        else:
            data.append(msg_dict)
            
        self._save_data(data)

    def get_all(self) -> List[Message]:
        data = self._load_data()
        return [Message(**d) for d in data]

    def get_pending(self) -> List[Message]:
        return [msg for msg in self.get_all() if msg.status == "PENDING"]

    def delete(self, message_id: str):
        data = self._load_data()
        data = [d for d in data if d["id"] != message_id]
        self._save_data(data)
        
    def update_status(self, message_id: str, status: str):
        data = self._load_data()
        for d in data:
            if d["id"] == message_id:
                d["status"] = status
                break
        self._save_data(data)
