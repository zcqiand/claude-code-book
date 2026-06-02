
from sqlalchemy.orm import Session
from app.models import ExpenseReport, ApprovalRecord, ReportStatus

class ReportService:
    def __init__(self, session: Session):
        self.session = session

    def create_report(self, submitter_id: int, title: str,
                      amount: float, category: str,
                      description: str = None) -> ExpenseReport:
        report = ExpenseReport(
            submitter_id=submitter_id,
            title=title,
            amount=amount,
            category=category,
            description=description,
            status="draft"
        )
        self.session.add(report)
        self.session.commit()
        return report

    def submit_report(self, report_id: int) -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.status != "draft":
            raise ValueError(f"只有草稿状态的报销单才能提交，当前状态: {report.status}")
        report.status = "pending_manager"
        self.session.commit()
        return report