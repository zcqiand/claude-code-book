from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    role = Column(String(20), nullable=False, default="employee")
    department = Column(String(50), nullable=False)
    manager_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    reports = relationship("ExpenseReport", back_populates="submitter")

class ExpenseReport(Base):
    __tablename__ = "expense_reports"
    id = Column(Integer, primary_key=True)
    submitter_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String(50), nullable=False)
    status = Column(String(20), default="draft")
    created_at = Column(DateTime, default=datetime.utcnow)
    submitter = relationship("User", back_populates="reports")
    approvals = relationship("ApprovalRecord", back_populates="report")
    attachments = relationship("Attachment", back_populates="report")