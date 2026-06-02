
    def reject_by_manager(self, report_id: int,
                          manager_id: int,
                          reason: str) -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.status != "pending_manager":
            raise ValueError("报销单不在经理审批状态")
        submitter = report.submitter
        if submitter.manager_id != manager_id:
            raise PermissionError("只能驳回直属下属的报销单")

        report.status = "draft"
        report.rejected_reason = reason
        record = ApprovalRecord(
            report_id=report_id,
            approver_id=manager_id,
            action="reject",
            comment=reason
        )
        self.session.add(record)
        self.session.commit()
        return report