
    def approve_by_finance(self, report_id: int,
                           finance_id: int,
                           comment: str = "") -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.status != "pending_finance":
            raise ValueError("报销单不在财务审核状态")
        report.status = "approved"
        record = ApprovalRecord(
            report_id=report_id,
            approver_id=finance_id,
            action="approve",
            comment=comment
        )
        self.session.add(record)
        self.session.commit()
        return report

    def mark_as_paid(self, report_id: int) -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.status != "approved":
            raise ValueError("只有已批准的单子才能打款")
        report.status = "paid"
        self.session.commit()
        return report