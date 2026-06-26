@SpringBootTest
@Testcontainers
class ExpenseRepositoryIT {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16")
        .withDatabaseName("expense_test")
        .withUsername("test")
        .withPassword("test");

    @DynamicPropertySource
    static void registerProperties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", postgres::getJdbcUrl);
        registry.add("spring.datasource.username", postgres::getUsername);
        registry.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired ExpenseReportRepository reportRepo;

    @Test
    void findByStatus_respectsFlywayMigrations() {
        // 真实 PostgreSQL 验证 Flyway V1-V5 迁移能正常跑
        reportRepo.save(ExpenseReport.builder()
            .submitterId(1L).title("差旅费").amount(new BigDecimal("800"))
            .category("travel").status(ExpenseStatus.DRAFT).build());

        assertThat(reportRepo.findByStatus(ExpenseStatus.DRAFT)).hasSize(1);
    }
}