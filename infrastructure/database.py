from peewee import SqliteDatabase, Model, CharField, AutoField
import os
import sys

def _get_db_path() -> str:
    """
    Resolves the DB path to %APPDATA%\\TeamsBotAutomator\\teams_bot.db.
    This guarantees write access whether running as a script or a compiled .exe.
    """
    app_data = os.environ.get("APPDATA", os.path.expanduser("~"))
    app_dir = os.path.join(app_data, "TeamsBotAutomator")
    os.makedirs(app_dir, exist_ok=True)
    return os.path.join(app_dir, "teams_bot.db")

db = SqliteDatabase(_get_db_path())

class BaseModel(Model):
    class Meta:
        database = db

class MessageModel(BaseModel):
    id = AutoField()
    content = CharField(max_length=2000)

class ContactModel(BaseModel):
    id = AutoField()
    name = CharField(max_length=255)
    identifier = CharField(max_length=500) # Expecting encrypted/hashed or raw depending on use case

def initialize_database():
    """Connects to the database and creates tables if they don't exist."""
    db.connect(reuse_if_open=True)
    db.create_tables([MessageModel, ContactModel])
    db.close()
