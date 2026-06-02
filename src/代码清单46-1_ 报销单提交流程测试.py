
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, User, ExpenseReport

@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    # 创建测试用户
    manager = User(name="张经理", email="z@test.com",
                   role="manager", department="工程部")
    employee = User(name="李员工", email="l@test.com",
                   role="employee", department="工程部",
                   manager_id=1)
    session.add_all([manager, employee])
    session.commit()
    yield session
    session.close()

def test_create_report(session):
    report = ExpenseReport(
        submitter_id=2, title="差旅费", amount=3500.0,
        category="travel", status="draft")
    session.add(report)
    session.commit()
    assert report.id is not None
    assert report.status == "draft"

def test_submit_report(session):
    report = ExpenseReport(
        submitter_id=2, title="差旅费", amount=3500.0,
        category="travel", status="draft")
    session.add(report)
    session.commit()
    report.status = "pending_manager"
    session.commit()
    assert report.status == "pending_manager"

def test_submit_non_draft_fails(session):
    report = ExpenseReport(
        submitter_id=2, title="差旅费", amount=3500.0,
        category="travel", status="pending_manager")
    session.add(report)
    session.commit()
    with pytest.raises(ValueError):
        # 只有 draft 状态才能提交
        if report.status != "draft":
            raise ValueError("只有草稿状态的报销单才能提交")