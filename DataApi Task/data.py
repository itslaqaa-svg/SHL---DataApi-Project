from sqlmodel import SQLModel, create_engine
from models import *

engine = create_engine('sqlite:///database.db')

def create_data():
    SQLModel.metadata.create_all(engine)

