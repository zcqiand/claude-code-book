public interface ExpenseReportRepository extends JpaRepository<ExpenseReport, Long> {
    List<ExpenseReport> findByStatus(ExpenseStatus status);
    List<ExpenseReport> findBySubmitterIdOrderByCreatedAtDesc(Long submitterId);
    List<ExpenseReport> findByAmountGreaterThanEqual(BigDecimal threshold);
    @Query("SELECT r FROM ExpenseReport r WHERE r.status = :status AND r.amount >= :minAmount")
    List<ExpenseReport> findPendingBigReports(@Param("status") ExpenseStatus status,
                                              @Param("minAmount") BigDecimal minAmount);
}

public interface ApprovalRecordRepository extends JpaRepository<ApprovalRecord, Long> {
    List<ApprovalRecord> findByReportIdOrderByActedAtAsc(Long reportId);
    Optional<ApprovalRecord> findTopByReportIdOrderByActedAtDesc(Long reportId);
    // 注意: JpaRepository 已暴露 save (insert only by application layer)
    // 但 deleteById 与 save 的 update 路径不在本 Repository 暴露 -- 由 application layer 约束
}

public interface ApprovalOpinionRepository extends JpaRepository<ApprovalOpinion, Long> {
    Optional<ApprovalOpinion> findTopByApprovalRecordIdOrderByGeneratedAtDesc(Long approvalRecordId);
}

public interface ReceiptRepository extends JpaRepository<Receipt, Long> {
    List<Receipt> findByReportIdOrderByUploadedAtDesc(Long reportId);
}

public interface AuditLogRepository extends JpaRepository<AuditLog, Long> {
    List<AuditLog> findByReportIdOrderByActedAtAsc(Long reportId);
    List<AuditLog> findByActorIdOrderByActedAtDesc(Long actorId);
    @Query("SELECT a FROM AuditLog a WHERE a.actedAt >= :since ORDER BY a.actedAt DESC")
    List<AuditLog> findRecentActions(@Param("since") Instant since);
}