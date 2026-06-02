
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc

class AuditLogService:
    def __init__(self, session: Session):
        self.session = session

    def get_report_timeline(self, report_id: int) -> list[dict]:
        """获取某张报销单的完整操作时间线"""
        report = self.session.query(ExpenseReport).get(report_id)
        if not report:
            raise ValueError(f"报销单 {report_id} 不存在")

        timeline = []

        # 1. 创建记录（来自 expense_reports 表）
        timeline.append({
            "action": "created",
            "actor_id": report.submitter_id,
            "actor_name": report.submitter.name,
            "timestamp": report.created_at.isoformat(),
            "detail": (
                f"创建报销单：{report.title}，"
                f"金额 {float(report.amount)} 元"
            ),
        })

        # 2. 审批记录（来自 approval_records 表）
        approval_records = (
            self.session.query(ApprovalRecord)
            .filter(ApprovalRecord.report_id == report_id)
            .order_by(ApprovalRecord.acted_at)
            .all()
        )
        for record in approval_records:
            timeline.append({
                "action": record.action,
                "actor_id": record.approver_id,
                "actor_name": record.approver.name,
                "timestamp": record.acted_at.isoformat(),
                "detail": (
                    f"{'批准' if record.action == 'approve' else '驳回'}"
                    f"报销单，意见：{record.comment or '无'}"
                ),
            })

        # 3. 状态变更（从审批记录推断）
        status_changes = self._infer_status_changes(report, approval_records)
        timeline.extend(status_changes)

        # 按时间排序
        timeline.sort(key=lambda x: x["timestamp"])
        return timeline

    def _infer_status_changes(
        self, report, approval_records: list
    ) -> list[dict]:
        """从审批记录推断状态变更历史"""
        changes = []
        if report.status != "draft" or approval_records:
            changes.append({
                "action": "status_change",
                "actor_id": report.submitter_id,
                "actor_name": report.submitter.name,
                "timestamp": report.created_at.isoformat(),
                "detail": f"状态变更：draft → pending_manager",
            })
        for i, record in enumerate(approval_records):
            if record.action == "approve":
                prev = "pending_manager" if i == 0 else "pending_finance"
                nxt = "pending_finance" if prev == "pending_manager" else "approved"
                changes.append({
                    "action": "status_change",
                    "actor_id": record.approver_id,
                    "actor_name": record.approver.name,
                    "timestamp": record.acted_at.isoformat(),
                    "detail": f"状态变更：{prev} → {nxt}",
                })
            elif record.action == "reject":
                changes.append({
                    "action": "status_change",
                    "actor_id": record.approver_id,
                    "actor_name": record.approver.name,
                    "timestamp": record.acted_at.isoformat(),
                    "detail": "状态变更：退回至 draft",
                })
        return changes