@SpringBootTest
@AutoConfigureTestDatabase(replace = Replace.ANY)
@ActiveProfiles("test")
@DisplayName("审批引擎 4 方法完整测试")
class ExpenseServiceApprovalTest {

    @Autowired ExpenseService service;
    @Autowired ExpenseReportRepository reportRepo;
    @Autowired UserRepository userRepo;
    @Autowired AuditLogRepository auditRepo;
    @Autowired ApprovalRecordRepository recordRepo;
    @MockBean OpinionModelClient mockLlm;                    // 屏蔽真实 LLM 调用

    User employee, manager, finance;
    ExpenseReport draftReport;

    @BeforeEach
    void setUp() {
        employee = userRepo.save(User.builder().name("员工")
            .email("e@e.com").role(EMPLOYEE).department("工程部").managerId(2L).build());
        manager = userRepo.save(User.builder().name("经理")
            .email("m@e.com").role(MANAGER).department("工程部").build());
        finance = userRepo.save(User.builder().name("财务")
            .email("f@e.com").role(FINANCE).department("财务部").build());
        draftReport = reportRepo.save(ExpenseReport.builder()
            .submitterId(employee.getId()).title("差旅费")
            .amount(new BigDecimal("800")).category("travel")
            .status(DRAFT).build());
    }

    // ========== submit 测试 ==========
    @Nested
    @DisplayName("submit 方法")
    class SubmitTests {

        @Test
        @DisplayName("DRAFT -> SUBMITTED 成功, 写 audit_log action='submit'")
        void submit_draft_succeeds() {
            when(mockLlm.generate(anyString())).thenReturn("""
                {"summary": "ok", "risk_level": "low", "suggestion": "批准"}
                """);

            service.submit(draftReport.getId(), employee.getId());

            ExpenseReport updated = reportRepo.findById(draftReport.getId()).orElseThrow();
            assertThat(updated.getStatus()).isEqualTo(SUBMITTED);
            assertThat(auditRepo.findByReportIdOrderByActedAtAsc(draftReport.getId()))
                .extracting(AuditLog::getAction).containsExactly("submit");
        }

        @Test
        @DisplayName("非 DRAFT 状态调用 submit 抛 IllegalStateTransitionException")
        void submit_nonDraft_throws() {
            draftReport.setStatus(SUBMITTED);
            reportRepo.save(draftReport);

            assertThatThrownBy(() -> service.submit(draftReport.getId(), employee.getId()))
                .isInstanceOf(IllegalStateTransitionException.class)
                .hasMessageContaining("DRAFT");
        }

        @Test
        @DisplayName("非提交人本人调 submit 抛 AccessDeniedException")
        void submit_notOwner_throws() {
            assertThatThrownBy(() -> service.submit(draftReport.getId(), manager.getId()))
                .isInstanceOf(AccessDeniedException.class);
        }
    }

    // ========== approve 测试 ==========
    @Nested
    @DisplayName("approve 方法")
    class ApproveTests {

        ExpenseReport submittedReport;

        @BeforeEach
        void submitFirst() {
            draftReport.setStatus(SUBMITTED);
            submittedReport = reportRepo.save(draftReport);
        }

        @Test
        @DisplayName("SUBMITTED -> APPROVED 成功, 写 audit_log + ApprovalRecord")
        void approve_submitted_succeeds() {
            when(mockLlm.generate(anyString())).thenReturn("""
                {"summary": "差旅合理", "risk_level": "low", "suggestion": "批准"}
                """);

            service.approve(submittedReport.getId(), manager.getId(), ApprovalLevel.MANAGER, "同意");

            ExpenseReport updated = reportRepo.findById(submittedReport.getId()).orElseThrow();
            assertThat(updated.getStatus()).isEqualTo(APPROVED);
            assertThat(auditRepo.findByReportIdOrderByActedAtAsc(submittedReport.getId()))
                .extracting(AuditLog::getAction).contains("approve");
            assertThat(recordRepo.findByReportId(submittedReport.getId())).isNotEmpty();
        }

        @Test
        @DisplayName("非经理调用 approve 抛 AccessDeniedException")
        void approve_wrongRole_throws() {
            assertThatThrownBy(() ->
                service.approve(submittedReport.getId(), employee.getId(), ApprovalLevel.MANAGER, ""))
                .isInstanceOf(AccessDeniedException.class);
        }

        @Test
        @DisplayName("DRAFT 状态不能 approve, 状态非法")
        void approve_draft_throws() {
            ExpenseReport draft = reportRepo.save(ExpenseReport.builder()
                .submitterId(employee.getId()).title("草稿")
                .amount(new BigDecimal("500")).category("meals")
                .status(DRAFT).build());

            assertThatThrownBy(() ->
                service.approve(draft.getId(), manager.getId(), ApprovalLevel.MANAGER, ""))
                .isInstanceOf(IllegalStateTransitionException.class);
        }
    }

    // ========== reject 测试 ==========
    @Nested
    @DisplayName("reject 方法")
    class RejectTests {

        @Test
        @DisplayName("SUBMITTED + 必填原因 -> REJECTED 成功, 写 audit_log 含原因")
        void reject_submitted_succeeds() {
            draftReport.setStatus(SUBMITTED);
            ExpenseReport report = reportRepo.save(draftReport);

            service.reject(report.getId(), manager.getId(), "金额超标");

            assertThat(reportRepo.findById(report.getId()).orElseThrow().getStatus())
                .isEqualTo(REJECTED);
            AuditLog log = auditRepo.findByReportIdOrderByActedAtAsc(report.getId()).get(0);
            assertThat(log.getAction()).isEqualTo("reject");
            assertThat(log.getDetails()).containsEntry("reason", "金额超标");
        }

        @Test
        @DisplayName("拒因为空抛 IllegalArgumentException（@NotBlank 触发）")
        void reject_blankReason_throws() {
            draftReport.setStatus(SUBMITTED);
            ExpenseReport report = reportRepo.save(draftReport);

            assertThatThrownBy(() -> service.reject(report.getId(), manager.getId(), ""))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("reject reason");
        }
    }

    // ========== markAsPaid 测试 ==========
    @Nested
    @DisplayName("markAsPaid 方法")
    class MarkAsPaidTests {

        @Test
        @DisplayName("APPROVED + 财务角色 -> PAID 成功, 写 audit_log action='markAsPaid'")
        void markAsPaid_approvedAsFinance_succeeds() {
            draftReport.setStatus(APPROVED);
            ExpenseReport report = reportRepo.save(draftReport);

            service.markAsPaid(report.getId(), finance.getId());

            assertThat(reportRepo.findById(report.getId()).orElseThrow().getStatus())
                .isEqualTo(PAID);
            assertThat(auditRepo.findByReportIdOrderByActedAtAsc(report.getId()))
                .extracting(AuditLog::getAction).contains("markAsPaid");
        }

        @Test
        @DisplayName("非财务角色调 markAsPaid 抛 AccessDeniedException（CLAUDE.md 职责分离）")
        void markAsPaid_asManager_throws() {
            draftReport.setStatus(APPROVED);
            ExpenseReport report = reportRepo.save(draftReport);

            assertThatThrownBy(() -> service.markAsPaid(report.getId(), manager.getId()))
                .isInstanceOf(AccessDeniedException.class)
                .hasMessageContaining("FINANCE");
        }

        @Test
        @DisplayName("非 APPROVED 状态不能 markAsPaid")
        void markAsPaid_wrongStatus_throws() {
            // 状态仍是 SUBMITTED
            assertThatThrownBy(() -> service.markAsPaid(draftReport.getId(), finance.getId()))
                .isInstanceOf(IllegalStateTransitionException.class);
        }
    }

    // ========== LLM 集成验证 ==========
    @Nested
    @DisplayName("LLM 集成与降级")
    class LlmIntegrationTests {

        @Test
        @DisplayName("正常 JSON 响应时生成 ApprovalOpinion 并持久化")
        void llm_returnsValidJson_persistsOpinion() {
            when(mockLlm.generate(anyString())).thenReturn("""
                {"summary": "差旅合理", "risk_level": "low", "suggestion": "批准"}
                """);
            draftReport.setStatus(SUBMITTED);
            ExpenseReport report = reportRepo.save(draftReport);
            ApprovalRecord record = recordRepo.save(ApprovalRecord.builder()
                .reportId(report.getId()).approverId(manager.getId())
                .level(ApprovalLevel.MANAGER).action("approve").actedAt(Instant.now()).build());

            String result = service.generateOpinion(report, record, ApprovalLevel.MANAGER);

            assertThat(result).isEqualTo("差旅合理");
            // 验证 prompt 包含关键信息
            verify(mockLlm).generate(argThat(prompt ->
                prompt.contains("800") && prompt.contains("差旅费") && prompt.contains("travel")));
        }

        @Test
        @DisplayName("LLM 返回非 JSON 时降级, summary 包含'LLM 生成失败'标记")
        void llm_returnsInvalidJson_fallsBack() {
            when(mockLlm.generate(anyString())).thenReturn("这真的不是 JSON");
            draftReport.setStatus(SUBMITTED);
            ExpenseReport report = reportRepo.save(draftReport);
            ApprovalRecord record = recordRepo.save(ApprovalRecord.builder()
                .reportId(report.getId()).approverId(manager.getId())
                .level(ApprovalLevel.MANAGER).action("approve").actedAt(Instant.now()).build());

            String result = service.generateOpinion(report, record, ApprovalLevel.MANAGER);

            // 降级返回 5 行总结, 含失败标记
            assertThat(result).contains("LLM 生成失败");
            assertThat(result.lines().count()).isLessThanOrEqualTo(5);
        }
    }
}