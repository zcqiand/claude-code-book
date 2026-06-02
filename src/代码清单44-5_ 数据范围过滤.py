
from app.models import ExpenseReport, User

def filter_by_role_scope(
    query, current_user: User, model=ExpenseReport
):
    """根据用户角色过滤查询的数据范围"""
    if current_user.role == Role.ADMIN:
        return query  # 管理员看全部
    elif current_user.role == Role.FINANCE:
        return query  # 财务看全部
    elif current_user.role == Role.MANAGER:
        # 经理看本部门全部 + 自己在其他部门的
        return query.filter(
            (User.department == current_user.department)
            | (ExpenseReport.submitter_id == current_user.id)
        )
    else:
        # 员工只看自己的
        return query.filter(
            ExpenseReport.submitter_id == current_user.id
        )