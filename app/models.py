from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime, date
from typing import List, Optional


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(db.String(100), nullable=False)
    SSN: Mapped[str] = mapped_column(db.String(11), nullable=False, unique=True)
    DOB: Mapped[date] = mapped_column(db.Date, nullable=False)
    address: Mapped[Optional[str]] = mapped_column(db.String(255), nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(db.String(15), nullable=False)
    email: Mapped[Optional[str]] = mapped_column(
        db.String(100), nullable=False, unique=True
    )
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )
    is_active: Mapped[bool] = mapped_column(db.Boolean, default=True, nullable=False)
