@EventListener
public void onReportSubmitted(ReportSubmittedEvent event) {
    User submitter = userRepo.findById(event.submitterId()).orElseThrow();
    User manager = userRepo.findById(submitter.getManagerId())
        .orElseThrow(() -> new UserNotFoundException(submitter.getManagerId()));
    // 只通知直属经理, 不通知其他经理
    emailNotifier.notifyApprovalRequest(manager.getEmail(), event.reportId());
}