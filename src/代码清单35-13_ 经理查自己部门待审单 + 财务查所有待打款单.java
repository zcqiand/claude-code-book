@Query("""
    SELECT r FROM ExpenseReport r
    WHERE r.status = :status
      AND r.submitterId IN (
          SELECT u.id FROM User u WHERE u.managerId = :managerId
      )
    ORDER BY r.createdAt DESC
    """)
List<ExpenseReport> findPendingByManager(@Param("status") ExpenseStatus status,
                                          @Param("managerId") Long managerId);