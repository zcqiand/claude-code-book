@PreAuthorize("hasRole('ADMIN')")
@PutMapping("/api/v1/admin/users/{id}/role")
public UserDto changeRole(@PathVariable Long id,
                          @Valid @RequestBody ChangeRoleRequest req) {
    User user = userRepo.findById(id).orElseThrow();
    String oldRole = user.getRole().name();
    user.setRole(UserRole.valueOf(req.getRole()));
    userRepo.save(user);

    // 关键: 写 audit_log 留痕
    auditLogService.record(AuditLog.builder()
        .actorId(SecurityContextHolder.currentUserId())
        .action("change_role")
        .targetType("user")
        .targetId(id)
        .details(Map.of(
            "old_role", oldRole,
            "new_role", req.getRole(),
            "reason", req.getChangeReason()))         // 变更原因必填
        .build());

    return UserDto.from(user);
}