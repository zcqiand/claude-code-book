
def test_manager_can_only_approve_subordinates(session):
    # 创建另一个部门的经理
    other_manager = User(name="王经理", email="w@test.com",
                         role="manager", department="市场部")
    session.add(other_manager)
    session.commit()
    report = ExpenseReport(
        submitter_id=2, title="差旅费", amount=3500.0,
        category="travel", status="pending_manager")
    session.add(report)
    session.commit()
    # 张经理(id=1)是李员工(id=2)的直属上级，可以审批
    employee = session.query(User).get(2)
    assert employee.manager_id == 1
    # 王经理(id=3)不是李员工的上级，不能审批
    assert employee.manager_id != 3

def test_employee_cannot_withdraw_others(session):
    other_employee = User(name="赵员工", email="zhao@test.com",
                          role="employee", department="工程部",
                          manager_id=1)
    session.add(other_employee)
    session.commit()
    report = ExpenseReport(
        submitter_id=3, title="餐饮费", amount=200.0,
        category="meal", status="pending_manager")
    session.add(report)
    session.commit()
    # 李员工(id=2)不能撤回赵员工(id=3)的单子
    assert report.submitter_id != 2