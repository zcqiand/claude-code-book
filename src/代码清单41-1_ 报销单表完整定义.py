
class ExpenseReport(Base):
    __tablename__ = "expense_reports"
    id = Column(Integer, primary_key=True)
    submitter_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String(50), nullable=False)
    status = Column(String(20), default="draft")
    description = Column(String(500), nullable=True)     # 报销说明
    rejected_reason = Column(String(500), nullable=True)  # 驳回原因
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow,
                        onupdate=datetime.utcnow)
    submitter = relationship("User", back_populates="reports")
    approvals = relationship("ApprovalRecord", back_populates="report",
                             cascade="all, delete-orphan")
    attachments = relationship("Attachment", back_populates="report",
                               cascade="all, delete-orphan")