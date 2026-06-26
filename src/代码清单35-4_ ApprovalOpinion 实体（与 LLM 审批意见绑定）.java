@Entity
@Table(name = "approval_opinion")
@Data @Builder @NoArgsConstructor @AllArgsConstructor
public class ApprovalOpinion {

    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "report_id", nullable = false)
    private Long reportId;

    @Column(name = "approval_record_id", nullable = false)
    private Long approvalRecordId;          -- 一条 approval_opinion 对应一条 approval_record

    @Column(name = "opinion_text", nullable = false, columnDefinition = "TEXT")
    private String opinionText;              -- LLM 生成的审批意见全文

    @Column(nullable = false, length = 50)
    private String model;                    -- "claude-opus-4-7"

    @Column(name = "prompt_tokens")
    private Integer promptTokens;

    @Column(name = "completion_tokens")
    private Integer completionTokens;

    @Column(name = "generated_at", nullable = false)
    private Instant generatedAt;
}