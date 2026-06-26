@SpringBootTest
@ActiveProfiles("test")
class ApprovalOpinionServiceTest {

    @Autowired ApprovalOpinionService opinionService;
    @Autowired ApprovalRecordRepository recordRepo;
    @Autowired ExpenseReportRepository reportRepo;

    @MockBean OpinionModelClient mockClient;                 -- Mock LLM client（不调真实 API）

    @Test
    void generateAndSave_parsesClaudeResponse() {
        when(mockClient.generate(anyString())).thenReturn("""
            {"summary": "差旅费合理", "risk_level": "low", "suggestion": "批准"}
            """);

        ExpenseReport report = reportRepo.save(ExpenseReport.builder()
            .submitterId(2L).title("差旅费").amount(new BigDecimal("800"))
            .category("travel").status(ExpenseStatus.SUBMITTED).build());
        ApprovalRecord record = recordRepo.save(ApprovalRecord.builder()
            .reportId(report.getId()).approverId(1L).level(ApprovalLevel.MANAGER)
            .action("approve").actedAt(Instant.now()).build());

        String summary = opinionService.generateAndSave(report, record, ApprovalLevel.MANAGER);

        assertThat(summary).isEqualTo("差旅费合理");
        verify(mockClient).generate(anyString());             -- 验证 LLM 被调用
    }

    @Test
    void generateAndSave_invalidJsonFallsBack() {
        when(mockClient.generate(anyString())).thenReturn("这不是 JSON");

        // 验证-修复循环失败后降级
        String summary = opinionService.generateAndSave(...);
        assertThat(summary).contains("LLM 生成失败");
    }
}