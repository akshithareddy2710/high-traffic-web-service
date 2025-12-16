from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base


class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(Integer, primary_key=True, index=True)
    item = Column(String, index=True)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

