@SpringBootTest
@AutoConfigureTestDatabase(replace = Replace.ANY)                 -- H2 内存库（dev/test profile）
@ActiveProfiles("test")
class ExpenseServiceTest {

    @Autowired ExpenseService expenseService;
    @Autowired ExpenseReportRepository reportRepo;
    @Autowired UserRepository userRepo;
    @Autowired AuditLogRepository auditRepo;

    @BeforeEach
    void setUp() {
        userRepo.save(User.builder().id(1L).name("张经理").email("z@e.com")
            .role(UserRole.MANAGER).department("工程部").build());
        userRepo.save(User.builder().id(2L).name("李员工").email("l@e.com")
            .role(UserRole.EMPLOYEE).department("工程部").managerId(1L).build());
    }

    @Test
    void submit_draft_changesStatusAndWritesAudit() {
        ExpenseReport report = reportRepo.save(ExpenseReport.builder()
            .submitterId(2L).title("差旅费").amount(new BigDecimal("800"))
            .category("travel").status(ExpenseStatus.DRAFT).build());

        expenseService.submit(report.getId(), 2L);

        ExpenseReport updated = reportRepo.findById(report.getId()).orElseThrow();
        assertThat(updated.getStatus()).isEqualTo(ExpenseStatus.SUBMITTED);
        assertThat(auditRepo.findByReportIdOrderByActedAtAsc(report.getId()))
            .extracting(AuditLog::getAction).containsExactly("submit");
    }

    @Test
    void submit_nonDraft_throwsIllegalState() {
        ExpenseReport report = reportRepo.save(ExpenseReport.builder()
            .submitterId(2L).title("差旅费").amount(new BigDecimal("800"))
            .category("travel").status(ExpenseStatus.SUBMITTED).build());

        assertThatThrownBy(() -> expenseService.submit(report.getId(), 2L))
            .isInstanceOf(IllegalStateTransitionException.class);
    }
}