@SpringBootTest
@Testcontainers
@Execution(ExecutionMode.CONCURRENT)        // JUnit 5 并行执行
class ExpenseRepositoryIT {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @DynamicPropertySource
    static void registerProperties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", postgres::getJdbcUrl);
        registry.add("spring.datasource.username", postgres::getUsername);
        registry.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired ExpenseReportRepository reportRepo;

    @TestFactory
    Stream<DynamicTest> parallelStatusQueries() {           // 动态测试, 每个方法独立线程
        return Stream.of(ExpenseStatus.values())
            .map(status -> DynamicTest.dynamicTest(
                "query " + status,
                () -> {
                    long count = reportRepo.countByStatus(status);
                    assertThat(count).isGreaterThanOrEqualTo(0);
                }
            ));
    }
}