
from datetime import datetime
from sqlalchemy import extract
import csv
import io

class ReportService:
    # ... summary_by_department 方法同上 ...

    def cross_report(self, department: str = None,
                     year: int = None,
                     month: int = None,
                     category: str = None) -> list[dict]:
        """多条件交叉查询：部门/年月/费用类型"""
        query = (
            self.session.query(
                User.department,
                extract("year", ExpenseReport.created_at).label("yr"),
                extract("month", ExpenseReport.created_at).label("mo"),
                ExpenseReport.category,
                func.sum(
                    cast(ExpenseReport.amount, Numeric(10, 2))
                ).label("total_amount"),
                func.count(ExpenseReport.id).label("report_count"),
            )
            .join(User, ExpenseReport.submitter_id == User.id)
            .filter(ExpenseReport.status == "paid")
        )
        if department:
            query = query.filter(User.department == department)
        if year:
            query = query.filter(
                extract("year", ExpenseReport.created_at) == year
            )
        if month:
            query = query.filter(
                extract("month", ExpenseReport.created_at) == month
            )
        if category:
            query = query.filter(ExpenseReport.category == category)

        rows = query.group_by(
            User.department, "yr", "mo", ExpenseReport.category
        ).all()

        return [
            {
                "department": r.department,
                "year": int(r.yr),
                "month": int(r.mo),
                "category": r.category,
                "total_amount": float(r.total_amount),
                "report_count": r.report_count,
            }
            for r in rows
        ]

    def export_csv(self, data: list[dict]) -> str:
        """将报表数据导出为 CSV 字符串"""
        if not data:
            return ""
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()