List<ApprovalRecord> findByReportIdOrderByActedAtAsc(Long reportId);     // approval_record
List<AuditLog>      findByReportIdOrderByActedAtAsc(Long reportId);      // audit_log
List<Receipt>       findByReportIdOrderByUploadedAtDesc(Long reportId);  // receipt