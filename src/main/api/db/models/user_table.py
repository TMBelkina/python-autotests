from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from src.main.api.db.base import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime, nullable=True)  # soft delete

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username}, role={self.role})>"