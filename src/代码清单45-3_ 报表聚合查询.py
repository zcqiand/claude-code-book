from sqlalchemy import func

def get_dashboard_stats(session: Session) -> dict:
    # 按部门汇总
    by_dept = session.query(
        User.department,
        func.count(ExpenseReport.id).label("count"),
        func.sum(ExpenseReport.amount).label("total")
    ).join(ExpenseReport, User.id == ExpenseReport.submitter_id
    ).group_by(User.department).all()

    # 按状态汇总
    by_status = session.query(
        ExpenseReport.status,
        func.count(ExpenseReport.id).label("count"),
        func.sum(ExpenseReport.amount).label("total")
    ).group_by(ExpenseReport.status).all()

    return {
        "by_department": [
            {"dept": r.department, "count": r.count,
             "total": float(r.total or 0)}
            for r in by_dept
        ],
        "by_status": [
            {"status": r.status, "count": r.count,
             "total": float(r.total or 0)}
            for r in by_status
        ]
    }