@Entity
@Table(name = "receipt")
@Data @Builder @NoArgsConstructor @AllArgsConstructor
public class Receipt {

    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "report_id", nullable = false)
    private Long reportId;

    @Column(name = "file_path", nullable = false, length = 500)
    private String filePath;

    @Column(name = "original_name", length = 200)
    private String originalName;

    @Column(name = "file_size")
    private Long fileSize;

    @Column(name = "mime_type", length = 50)
    private String mimeType;

    @Column(name = "ocr_result", columnDefinition = "TEXT")
    private String ocrResult;               -- OCR 识别结果，第 37 章写入

    @Column(name = "uploaded_at", nullable = false)
    private Instant uploadedAt;
}

@Entity
@Table(name = "audit_log")
@Data @Builder @NoArgsConstructor @AllArgsConstructor
public class AuditLog {

    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "report_id")
    private Long reportId;                   -- 可空: 不一定每条审计都关联报销单

    @Column(name = "actor_id", nullable = false)
    private Long actorId;

    @Column(nullable = false, length = 50)
    private String action;                   -- "create" | "submit" | "approve" | "reject" | "pay" | "delete"

    @Column(columnDefinition = "TEXT")
    private String detail;                   -- JSON 格式存详细操作

    @Column(name = "acted_at", nullable = false)
    private Instant actedAt;
}