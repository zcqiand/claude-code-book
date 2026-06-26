// 反例: 每个 Service 方法都重复 5 个状态判断
public ExpenseReport approveAsManager(...) {
    if (report.getStatus() == DRAFT) throw new IllegalState("DRAFT 不能审批");
    if (report.getStatus() == APPROVED) throw new IllegalState("已批准");
    if (report.getStatus() == REJECTED) throw new IllegalState("已驳回");
    if (report.getStatus() == PAID) throw new IllegalState("已打款");
    if (report.getStatus() != SUBMITTED) throw new IllegalState("非 SUBMITTED");
    // ... 实际审批逻辑
}