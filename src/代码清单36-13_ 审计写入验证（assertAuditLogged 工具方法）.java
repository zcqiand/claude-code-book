private void assertAuditLogged(Long reportId, String action, Long actorId) {
    List<AuditLog> logs = auditRepo.findByReportIdOrderByActedAtAsc(reportId);
    assertThat(logs).extracting(AuditLog::getAction).contains(action);
    assertThat(logs).filteredOn(l -> l.getAction().equals(action))
        .extracting(AuditLog::getActorId).contains(actorId);
}

// 用法
@Test
void approveAsManager_writesAuditLog() {
    // ... 准备数据 ...
    approvalService.approveAsManager(reportId, managerId, "同意");
    assertAuditLogged(reportId, "approve", managerId);  -- 审计必须写
}