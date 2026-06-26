@Component
public class ExpensePermissionEvaluator implements PermissionEvaluator {

    private final UserRepository userRepo;
    private final ExpenseReportRepository reportRepo;

    @Override
    public boolean hasPermission(Authentication auth, Object targetDomainObject, Object permission) {
        UserPrincipal principal = (UserPrincipal) auth.getPrincipal();
        User user = userRepo.findById(principal.getId()).orElseThrow();
        Permission p = Permission.valueOf(permission.toString());

        return switch (p) {
            case CREATE_REPORT, SUBMIT_REPORT -> true;
            case EDIT_REPORT -> canEdit(user, targetDomainObject);
            case APPROVE_AS_MANAGER -> canApproveAsManager(user, targetDomainObject);
            case APPROVE_AS_DIRECTOR_FINANCE -> canApproveAsDirectorFinance(user, targetDomainObject);
            case MARK_PAID -> user.getRole() == UserRole.FINANCE;
            case VIEW_OWN_REPORTS -> true;
            case MANAGE_USERS -> user.getRole() == UserRole.ADMIN;
        };
    }

    private boolean canEdit(User user, Object target) {
        if (user.getRole() == UserRole.ADMIN) return true;
        if (user.getRole() != UserRole.EMPLOYEE && user.getRole() != UserRole.MANAGER) return false;
        Long reportId = (Long) target;
        return reportRepo.findById(reportId)
            .map(r -> r.getSubmitterId().equals(user.getId()))
            .orElse(false);
    }

    private boolean canApproveAsManager(User user, Object target) {
        if (user.getRole() != UserRole.MANAGER) return false;
        Long reportId = (Long) target;
        return reportRepo.findById(reportId)
            .map(r -> userRepo.findById(r.getSubmitterId())
                .map(s -> s.getManagerId().equals(user.getId()))
                .orElse(false))
            .orElse(false);
    }

    private boolean canApproveAsDirectorFinance(User user, Object target) {
        if (user.getRole() != UserRole.FINANCE) return false;
        Long reportId = (Long) target;
        return reportRepo.findById(reportId)
            .map(r -> r.getAmount().compareTo(new BigDecimal("1000")) >= 0)   -- 金额 >= 1000 才需要财务总监
            .orElse(false);
    }

    @Override
    public boolean hasPermission(Authentication auth, Serializable targetId, String targetType, Object permission) {
        return hasPermission(auth, targetId, permission);                 -- 委托给主方法
    }
}