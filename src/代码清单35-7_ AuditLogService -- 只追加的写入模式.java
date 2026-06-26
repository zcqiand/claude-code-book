@Service
@RequiredArgsConstructor
public class AuditLogService {

    private final AuditLogRepository repository;

    @Transactional
    public void log(Long reportId, Long actorId, String action, String detail) {
        AuditLog entry = AuditLog.builder()
            .reportId(reportId)
            .actorId(actorId)
            .action(action)
            .detail(detail)
            .actedAt(Instant.now())
            .build();
        repository.save(entry);                  -- save 只做 INSERT，不做 UPDATE
    }

    // 没有 update() / delete() / deleteById() 公共方法 -- 编译期保证
}