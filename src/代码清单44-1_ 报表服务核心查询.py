
from sqlalchemy.orm import Session
from sqlalchemy import func, cast, Numeric
from app.models import ExpenseReport, User

class ReportService:
    def __init__(self, session: Session):
        self.session = session

    def summary_by_department(self) -> list[dict]:
        """按部门汇总已打款报销金额"""
        rows = (
            self.session.query(
                User.department,
                func.sum(
                    cast(ExpenseReport.amount, Numeric(10, 2))
                ).label("total_amount"),
                func.count(ExpenseReport.id).label("report_count"),
            )
            .join(User, ExpenseReport.submitter_id == User.id)
            .filter(ExpenseReport.status == "paid")
            .group_by(User.department)
            .all()
        )
        return [
            {
                "department": r.department,
                "total_amount": float(r.total_amount),
                "report_count": r.report_count,
            }
            for r in rows
        ]