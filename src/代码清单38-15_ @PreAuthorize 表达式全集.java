// 1. hasRole -- 角色判断
@PreAuthorize("hasRole('MANAGER')")                                            // 角色 = MANAGER
@PreAuthorize("hasAnyRole('MANAGER', 'FINANCE')")                              // 任一角色

// 2. hasAuthority -- 权限判断 (authority 常以 ROLE_ 开头)
@PreAuthorize("hasAuthority('APPROVE_AS_MANAGER')")

// 3. hasPermission -- 自定义权限判断 (委托给 PermissionEvaluator)
@PreAuthorize("hasPermission(#id, 'ExpenseReport', 'APPROVE_AS_MANAGER')")     -- 资源级
@PreAuthorize("hasPermission(#reportDto.submitterId, 'User', 'CREATE_REPORT')") -- 跨实体

// 4. SpEL 组合 -- 复杂判断
@PreAuthorize("hasRole('MANAGER') and #comment.length() > 0")                  -- 角色 + 参数校验
@PreAuthorize("hasRole('FINANCE') and #amount.compareTo(new BigDecimal('1000')) >= 0")

// 5. authentication -- 直接读 Authentication
@PreAuthorize("authentication.principal.id == #submitterId")                    -- 当前用户是提交人