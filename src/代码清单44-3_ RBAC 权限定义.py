
from enum import Enum
from functools import wraps

class Role(Enum):
    EMPLOYEE = "employee"
    MANAGER = "manager"
    FINANCE = "finance"
    ADMIN = "admin"

class Permission(Enum):
    CREATE_REPORT = "create_report"
    EDIT_REPORT = "edit_report"
    SUBMIT_REPORT = "submit_report"
    APPROVE_MANAGER = "approve_manager"
    APPROVE_FINANCE = "approve_finance"
    MAKE_PAYMENT = "make_payment"
    VIEW_REPORT = "view_report"
    MANAGE_USERS = "manage_users"

# 角色-权限映射表（对应第40章表40-2）
ROLE_PERMISSIONS: dict[Role, set[Permission]] = {
    Role.EMPLOYEE: {
        Permission.CREATE_REPORT,
        Permission.EDIT_REPORT,
        Permission.SUBMIT_REPORT,
        Permission.VIEW_REPORT,
    },
    Role.MANAGER: {
        Permission.CREATE_REPORT,
        Permission.EDIT_REPORT,
        Permission.SUBMIT_REPORT,
        Permission.APPROVE_MANAGER,
        Permission.VIEW_REPORT,
    },
    Role.FINANCE: {
        Permission.CREATE_REPORT,
        Permission.SUBMIT_REPORT,
        Permission.APPROVE_FINANCE,
        Permission.MAKE_PAYMENT,
        Permission.VIEW_REPORT,
    },
    Role.ADMIN: {
        Permission.CREATE_REPORT,
        Permission.EDIT_REPORT,
        Permission.SUBMIT_REPORT,
        Permission.VIEW_REPORT,
        Permission.MANAGE_USERS,
    },
}