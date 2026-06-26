public enum ApprovalLevel {
    MANAGER,              -- 直属经理审批（金额 < 1000）
    DIRECTOR_FINANCE      -- 财务总监审批（金额 >= 1000 的两级审批第二级）
}

@Entity
@Table(name = "approval_record")
@Data @Builder @NoArgsConstructor @AllArgsConstructor
public class ApprovalRecord {

    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "report_id", nullable = false)
    private Long reportId;

    @Column(name = "approver_id", nullable = false)
    private Long approverId;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private ApprovalLevel level;

    @Column(nullable = false, length = 20)
    private String action;                  -- "approve" | "reject"

    @Column(columnDefinition = "TEXT")
    private String comment;

    @Column(name = "acted_at", nullable = false)
    private Instant actedAt;
}