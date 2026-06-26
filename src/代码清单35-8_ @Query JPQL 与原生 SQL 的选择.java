// JPQL -- 跨数据库可移植, 用实体名 + 字段名
@Query("SELECT r FROM ExpenseReport r WHERE r.status = :status AND r.amount >= :minAmount")
List<ExpenseReport> findPendingBigReports(@Param("status") ExpenseStatus status,
                                          @Param("minAmount") BigDecimal minAmount);

// 原生 SQL -- 跨数据库不可移植, 用表名 + 列名
@Query(value = "SELECT * FROM expense_report WHERE status = :status AND amount >= :minAmount " +
               "AND created_at >= NOW() - INTERVAL '30 days'", nativeQuery = true)
List<ExpenseReport> findRecentPendingBigReports(@Param("status") String status,
                                                  @Param("minAmount") BigDecimal minAmount);