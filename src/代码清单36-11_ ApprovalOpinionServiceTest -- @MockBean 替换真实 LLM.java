@SpringBootTest
@ActiveProfiles("test")
class ApprovalOpinionServiceTest {

    @Autowired ApprovalOpinionService opinionService;
    @Autowired ApprovalOpinionRepository opinionRepo;
    @Autowired ExpenseReportRepository reportRepo;
    @Autowired ApprovalRecordRepository recordRepo;

    @MockBean OpinionModelClient mockClient;                 -- 替换 AnthropicOpinionClient

    @Test
    void generateAndSave_parsesValidJson() {
        when(mockClient.generate(anyString())).thenReturn("""
            {
              "summary": "差旅费 3500 元含交通 1200 + 住宿 2300，附 3 张票据齐全",
              "risk_level": "low",
              "suggestion": "建议批准",
              "prompt_tokens": 280,
              "completion_tokens": 95
            }
            """);

        ExpenseReport report = reportRepo.save(ExpenseReport.builder()
            .submitterId(4L).title("北京出差").amount(new BigDecimal("3500"))
            .category("travel").status(ExpenseStatus.SUBMITTED).build());
        ApprovalRecord record = recordRepo.save(ApprovalRecord.builder()
            .reportId(report.getId()).approverId(3L).level(ApprovalLevel.MANAGER)
            .action("approve").comment("同意").actedAt(Instant.now()).build());

        String summary = opinionService.generateAndSave(report, record, ApprovalLevel.MANAGER);

        assertThat(summary).contains("差旅费 3500 元");
        assertThat(summary).doesNotContain("LLM 生成失败");

        ApprovalOpinion saved = opinionRepo
            .findTopByApprovalRecordIdOrderByGeneratedAtDesc(record.getId()).orElseThrow();
        assertThat(saved.getModel()).isEqualTo("claude-opus-4-7");
        assertThat(saved.getPromptTokens()).isEqualTo(280);
        assertThat(saved.getCompletionTokens()).isEqualTo(95);

        verify(mockClient, times(1)).generate(anyString());   -- 验证 LLM 被调一次
    }

    @Test
    void generateAndSave_invalidJsonThenRepairThenSuccess() {
        // 第一次返回无效 JSON, 第二次返回修复后的 JSON
        when(mockClient.generate(anyString()))
            .thenReturn("这不是 JSON")                                            -- 第一次失败
            .thenReturn("""
                {"summary": "已修复", "risk_level": "low", "suggestion": "批准"}
                """);                                                            -- 第二次成功

        // ... 同上准备 report / record ...
        String summary = opinionService.generateAndSave(report, record, ApprovalLevel.MANAGER);

        assertThat(summary).isEqualTo("已修复");
        verify(mockClient, times(2)).generate(anyString());   -- 验证修复循环跑了两次
    }

    @Test
    void generateAndSave_maxAttemptsFallsBack() {
        when(mockClient.generate(anyString())).thenReturn("永远不是 JSON");

        // ... 同上准备 report / record ...
        String summary = opinionService.generateAndSave(report, record, ApprovalLevel.MANAGER);

        assertThat(summary).contains("LLM 生成失败，需人工复核");
        verify(mockClient, times(2)).generate(anyString());   -- 验证最大重试 2 次
    }
}