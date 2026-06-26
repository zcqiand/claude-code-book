@SpringBootTest
@Testcontainers
@ActiveProfiles("test")
class ReportServiceIT {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16");

    @DynamicPropertySource
    static void register(DynamicPropertyRegistry r) {
        r.add("spring.datasource.url", postgres::getJdbcUrl);
        r.add("spring.datasource.username", postgres::getUsername);
        r.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired ReportService reportService;
    @Autowired ExpenseReportRepository reportRepo;
    @Autowired UserRepository userRepo;
    @MockBean Authentication auth;

    @Test
    void crossReport_departmentMonthCategory_groupsCorrectly() {
        // Given: 3 个部门 × 2 个月 × 2 类别的 PAID 报销
        seedReport("工程部", 2025, 1, "travel", new BigDecimal("1500"));
        seedReport("工程部", 2025, 1, "office", new BigDecimal("800"));
        seedReport("工程部", 2025, 2, "travel", new BigDecimal("2200"));
        seedReport("财务部", 2025, 1, "travel", new BigDecimal("500"));

        // When: 查 2025 年 1 月工程部 travel
        List<CrossSummary> result = reportService.crossReport("工程部", 2025, 1, "travel");

        // Then: 1 行, totalAmount=1500, reportCount=1
        assertThat(result).hasSize(1);
        assertThat(result.get(0).totalAmount()).isEqualByComparingTo("1500");
        assertThat(result.get(0).reportCount()).isEqualTo(1);
    }

    @Test
    void listForCurrentUser_employee_seeOnlyOwn() {
        User employee = userRepo.save(User.builder().id(1L).role(UserRole.EMPLOYEE)
            .email("e@x.com").name("李员工").department("工程部").build());
        seedReportForSubmitter(1L, new BigDecimal("500"));
        seedReportForSubmitter(2L, new BigDecimal("800"));            -- 别人的报销单

        when(auth.getPrincipal()).thenReturn(new UserPrincipal(employee));

        List<ExpenseReport> visible = reportService.listForCurrentUser(1L);
        assertThat(visible).hasSize(1);
        assertThat(visible.get(0).getSubmitterId()).isEqualTo(1L);
    }
}