
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import User, ExpenseReport, ApprovalRecord

engine = create_engine("sqlite:///data/expense.db")
Session = sessionmaker(bind=engine)
session = Session()

# 验证：查询经理的下属
manager = session.query(User).filter_by(role="manager").first()
subordinates = session.query(User).filter_by(manager_id=manager.id).all()
print(f"{manager.name} 的下属: {[u.name for u in subordinates]}")

# 验证：查询报销单的审批记录
report = session.query(ExpenseReport).first()
print(f"报销单 '{report.title}' 的审批记录:")
for a in report.approvals:
    print(f"  {a.approver.name}: {a.action} ({a.comment})")