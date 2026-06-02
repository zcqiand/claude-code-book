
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