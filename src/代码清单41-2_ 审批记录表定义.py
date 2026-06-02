
class ApprovalRecord(Base):
    __tablename__ = "approval_records"
    id = Column(Integer, primary_key=True)
    report_id = Column(Integer, ForeignKey("expense_reports.id"),
                       nullable=False)
    approver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String(20), nullable=False)  # approve / reject
    comment = Column(String(500), nullable=True)
    acted_at = Column(DateTime, default=datetime.utcnow)
    report = relationship("ExpenseReport", back_populates="approvals")
    approver = relationship("User")