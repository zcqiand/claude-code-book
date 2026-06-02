
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, User, ExpenseReport, ApprovalRecord, Attachment

engine = create_engine("sqlite:///data/expense.db")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# 创建用户
admin = User(name="管理员", email="admin@example.com",
             role="admin", department="管理层")
finance = User(name="王财务", email="wang@example.com",
               role="finance", department="财务部")
manager = User(name="张经理", email="zhang@example.com",
               role="manager", department="工程部")
employee = User(name="李员工", email="li@example.com",
                role="employee", department="工程部",
                manager_id=3)  # 张经理的 id
for u in [admin, finance, manager, employee]:
    session.add(u)
session.commit()

# 创建报销单
report = ExpenseReport(submitter_id=4, title="差旅费报销",
                       amount=3500.0, category="travel",
                       status="pending_finance",
                       description="北京出差交通+住宿")
session.add(report)
session.commit()

# 创建审批记录（经理已批准）
approval = ApprovalRecord(report_id=1, approver_id=3,
                          action="approve",
                          comment="同意，费用合理")
session.add(approval)
session.commit()

print(f"用户数: {session.query(User).count()}")
print(f"报销单数: {session.query(ExpenseReport).count()}")
print(f"审批记录数: {session.query(ApprovalRecord).count()}")