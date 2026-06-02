
    def withdraw_report(self, report_id: int,
                        submitter_id: int) -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.submitter_id != submitter_id:
            raise PermissionError("只能撤回自己的报销单")
        if report.status != "pending_manager":
            raise ValueError("只有待经理审批的单子才能撤回")
        report.status = "draft"
        self.session.commit()
        return report