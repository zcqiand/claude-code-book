from dataclasses import dataclass
from enum import Enum
from typing import Optional

class Role(Enum):
    EMPLOYEE = "employee"
    MANAGER = "manager"
    FINANCE = "finance"
    ADMIN = "admin"

class ReportStatus(Enum):
    DRAFT = "draft"
    PENDING_MANAGER = "pending_manager"
    PENDING_FINANCE = "pending_finance"
    APPROVED = "approved"
    REJECTED = "rejected"
    PAID = "paid"

@dataclass
class User:
    id: int
    name: str
    email: str
    role: Role
    department: str
    manager_id: Optional[int] = None

    def can_approve(self, report_submitter: "User") -> bool:
        if self.role == Role.MANAGER:
            return report_submitter.manager_id == self.id
        if self.role == Role.FINANCE:
            return True  # 财务可以审核所有待审单子
        return False