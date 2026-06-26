@SpringBootTest
@ActiveProfiles("test")
class PermissionMatrixTest {

    @Autowired ExpensePermissionEvaluator evaluator;
    @MockBean UserRepository userRepo;
    @MockBean ExpenseReportRepository reportRepo;
    @MockBean Authentication auth;

    // 4 个测试用户
    private final User employee = User.builder().id(1L).role(UserRole.EMPLOYEE).build();
    private final User manager   = User.builder().id(2L).role(UserRole.MANAGER).build();
    private final User finance   = User.builder().id(3L).role(UserRole.FINANCE).build();
    private final User admin     = User.builder().id(4L).role(UserRole.ADMIN).build();

    @Test
    void matrix_all32Combinations() {
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(employee));
        when(userRepo.findById(1L)).thenReturn(Optional.of(employee));
        // ... mock 其他 3 个用户 ...

        // CREATE_REPORT: 4 角色全部 ✓
        for (User u : List.of(employee, manager, finance, admin)) {
            when(auth.getPrincipal()).thenReturn(new UserPrincipal(u));
            assertThat(evaluator.hasPermission(auth, 1L, "ExpenseReport", "CREATE_REPORT"))
                .as("CREATE_REPORT for " + u.getRole()).isTrue();
        }

        // EDIT_REPORT: 员工/经理只能编辑自己的, 财务 ✗, 管理员全部 ✓
        when(reportRepo.findById(1L)).thenReturn(Optional.of(
            ExpenseReport.builder().submitterId(1L).amount(new BigDecimal("500"))
                .status(ExpenseStatus.DRAFT).build()));
        for (User u : List.of(employee, manager)) {
            when(auth.getPrincipal()).thenReturn(new UserPrincipal(u));
            assertThat(evaluator.hasPermission(auth, 1L, "ExpenseReport", "EDIT_REPORT"))
                .as("EDIT_REPORT for " + u.getRole() + " on own report").isTrue();
        }
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(finance));
        assertThat(evaluator.hasPermission(auth, 1L, "ExpenseReport", "EDIT_REPORT"))
            .as("EDIT_REPORT for FINANCE must be ✗").isFalse();

        // APPROVE_AS_MANAGER: 只有经理对直属下属 ✓
        when(userRepo.findById(99L)).thenReturn(Optional.of(
            User.builder().id(99L).managerId(2L).role(UserRole.EMPLOYEE).build()));
        when(reportRepo.findById(99L)).thenReturn(Optional.of(
            ExpenseReport.builder().submitterId(99L).amount(new BigDecimal("500"))
                .status(ExpenseStatus.SUBMITTED).build()));
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(manager));
        assertThat(evaluator.hasPermission(auth, 99L, "ExpenseReport", "APPROVE_AS_MANAGER"))
            .as("APPROVE_AS_MANAGER for direct report").isTrue();

        // APPROVE_AS_DIRECTOR_FINANCE: 财务 + 金额 ≥ 1000 才 ✓
        when(reportRepo.findById(1L)).thenReturn(Optional.of(
            ExpenseReport.builder().submitterId(1L).amount(new BigDecimal("3500"))
                .status(ExpenseStatus.SUBMITTED).build()));
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(finance));
        assertThat(evaluator.hasPermission(auth, 1L, "ExpenseReport", "APPROVE_AS_DIRECTOR_FINANCE"))
            .as("APPROVE_AS_DIRECTOR_FINANCE for amount>=1000").isTrue();

        // MARK_PAID: 只有 FINANCE 角色 ✓
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(finance));
        assertThat(evaluator.hasPermission(auth, 1L, "ExpenseReport", "MARK_PAID"))
            .as("MARK_PAID for FINANCE").isTrue();

        // MANAGE_USERS: 只有 ADMIN 角色 ✓
        when(auth.getPrincipal()).thenReturn(new UserPrincipal(admin));
        assertThat(evaluator.hasPermission(auth, null, "User", "MANAGE_USERS"))
            .as("MANAGE_USERS for ADMIN").isTrue();

        // ... 共 32 个组合 ...
    }
}