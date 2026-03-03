from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Workstation(Base):
    __tablename__ = "workstations"
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Worker(Base):
    __tablename__ = "workers"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    workstation_id = Column(Integer, ForeignKey("workstations.id"))

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True)
    worker_id = Column(Integer, ForeignKey("workers.id"))
    status = Column(String)
    product_count = Column(Integer, default=0)
    timestamp = Column(DateTime, default=datetime.utcnow)