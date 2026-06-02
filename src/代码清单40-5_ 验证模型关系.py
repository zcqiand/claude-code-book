from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import User, ExpenseReport

engine = create_engine("sqlite:///data/expense.db")
Session = sessionmaker(bind=engine)
session = Session()

# 创建经理
manager = User(name="张经理", email="zhang@example.com",
               role="manager", department="工程部")
session.add(manager)
session.commit()

# 创建员工，关联到经理
employee = User(name="李员工", email="li@example.com",
                role="employee", department="工程部",
                manager_id=manager.id)
session.add(employee)
session.commit()

# 创建报销单
report = ExpenseReport(submitter_id=employee.id,
                       title="差旅费报销",
                       amount=3500.0,
                       category="travel",
                       status="draft")
session.add(report)
session.commit()

print(f"用户: {employee.name}, 经理: {manager.name}")
print(f"报销单: {report.title}, 金额: {report.amount}")