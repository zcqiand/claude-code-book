@Component
public class ExpenseStatusMachine {

    private static final Map<ExpenseStatus, Set<Action>> TRANSITIONS = Map.of(
        DRAFT,      Set.of(SUBMIT, EDIT),
        SUBMITTED,  Set.of(WITHDRAW, APPROVE_AS_MANAGER, APPROVE_AS_DIRECTOR, REJECT),
        APPROVED,   Set.of(MARK_PAID),
        REJECTED,   Set.of(REOPEN),                          // 实际生产不开放，仅枚举占位
        PAID,       Set.of()                                 // 终态，无后续动作
    );

    public void checkTransition(ExpenseStatus current, Action action) {
        if (!TRANSITIONS.getOrDefault(current, Set.of()).contains(action)) {
            throw new IllegalStateTransitionException(
                current + " 状态不允许 " + action + "，允许: " + TRANSITIONS.get(current));
        }
    }
}