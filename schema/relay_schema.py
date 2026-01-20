# model/relay_model.py
from sqlalchemy import Column, Integer, Boolean
from database import Base
from sqlalchemy.orm import relationship

class Relay(Base):
    __tablename__ = "relay"
    id = Column(Integer, primary_key=True, index=True)
    is_on = Column(Boolean, default=False)

