@Service
@RequiredArgsConstructor
public class AuditLogService {

    private final AuditLogRepository auditLogRepo;
    private final UserRepository userRepo;

    public List<AuditTimelineEntry> getReportTimeline(Long reportId) {
        return auditLogRepo.findByReportIdOrderByActedAtAsc(reportId).stream()
            .map(log -> {
                User actor = userRepo.findById(log.getActorId()).orElse(null);
                return new AuditTimelineEntry(
                    log.getId(),
                    log.getAction(),
                    actor != null ? actor.getName() : "(已删除用户)",
                    actor != null ? actor.getRole().name() : "UNKNOWN",
                    log.getDetail(),
                    log.getActedAt()
                );
            })
            .toList();
    }

    @Transactional
    public void log(Long reportId, Long actorId, String action, String detail) {
        AuditLog entry = AuditLog.builder()
            .reportId(reportId)
            .actorId(actorId)
            .action(action)
            .detail(detail)
            .actedAt(Instant.now())
            .build();
        auditLogRepo.save(entry);
    }
}

public record AuditTimelineEntry(
    Long id,
    String action,
    String actorName,
    String actorRole,
    String detail,
    Instant actedAt
) {}