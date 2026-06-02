
class ApprovalService:
    def __init__(self, session: Session):
        self.session = session

    def approve_by_manager(self, report_id: int,
                           manager_id: int,
                           comment: str = "") -> ExpenseReport:
        report = self.session.query(ExpenseReport).get(report_id)
        if report.status != "pending_manager":
            raise ValueError("报销单不在经理审批状态")
        # 验证经理权限：只能审批下属的单子
        submitter = report.submitter
        if submitter.manager_id != manager_id:
            raise PermissionError("只能审批直属下属的报销单")

        report.status = "pending_finance"
        record = ApprovalRecord(
            report_id=report_id,
            approver_id=manager_id,
            action="approve",
            comment=comment
        )
        self.session.add(record)
        self.session.commit()
        return report