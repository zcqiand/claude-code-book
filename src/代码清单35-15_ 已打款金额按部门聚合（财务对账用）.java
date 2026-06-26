@Query("""
    SELECT u.department AS department,
           COALESCE(SUM(r.amount), 0) AS totalAmount,
           COUNT(r.id) AS reportCount
    FROM ExpenseReport r
    JOIN User u ON r.submitterId = u.id
    WHERE r.status = com.zcqiand.expense.entity.ExpenseStatus.PAID
    GROUP BY u.department
    """)
List<DepartmentPaidSummary> paidSummaryByDepartment();