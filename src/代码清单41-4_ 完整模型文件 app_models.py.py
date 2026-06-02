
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
    description = Column(String(500), nullable=True)
    rejected_reason = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow,
                        onupdate=datetime.utcnow)
    submitter = relationship("User", back_populates="reports")
    approvals = relationship("ApprovalRecord", back_populates="report",
                             cascade="all, delete-orphan")
    attachments = relationship("Attachment", back_populates="report",
                               cascade="all, delete-orphan")

class ApprovalRecord(Base):
    __tablename__ = "approval_records"
    id = Column(Integer, primary_key=True)
    report_id = Column(Integer, ForeignKey("expense_reports.id"),
                       nullable=False)
    approver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String(20), nullable=False)
    comment = Column(String(500), nullable=True)
    acted_at = Column(DateTime, default=datetime.utcnow)
    report = relationship("ExpenseReport", back_populates="approvals")
    approver = relationship("User")

class Attachment(Base):
    __tablename__ = "attachments"
    id = Column(Integer, primary_key=True)
    report_id = Column(Integer, ForeignKey("expense_reports.id"),
                       nullable=False)
    file_path = Column(String(500), nullable=False)
    original_name = Column(String(200), nullable=True)
    file_size = Column(Integer, nullable=True)
    ocr_result = Column(String(1000), nullable=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    report = relationship("ExpenseReport", back_populates="attachments")