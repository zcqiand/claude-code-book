public List<CrossSummary> crossReport(String department, Integer year, Integer month, String category) {
    StringBuilder jpql = new StringBuilder("""
        SELECT u.department AS department,
               EXTRACT(YEAR FROM er.createdAt) AS year,
               EXTRACT(MONTH FROM er.createdAt) AS month,
               er.category AS category,
               COALESCE(SUM(er.amount), 0) AS totalAmount,
               COUNT(er.id) AS reportCount
        FROM ExpenseReport er
        JOIN User u ON er.submitterId = u.id
        WHERE er.status = :paidStatus
        """);
    StringBuilder where = new StringBuilder();
    if (department != null) where.append(" AND u.department = :department");
    if (year != null)      where.append(" AND EXTRACT(YEAR FROM er.createdAt) = :year");
    if (month != null)     where.append(" AND EXTRACT(MONTH FROM er.createdAt) = :month");
    if (category != null)  where.append(" AND er.category = :category");
    jpql.append(where).append(" GROUP BY u.department, year, month, er.category");

    var query = em.createQuery(jpql.toString(), Tuple.class)
        .setParameter("paidStatus", ExpenseStatus.PAID);
    if (department != null) query.setParameter("department", department);
    if (year != null)      query.setParameter("year", year);
    if (month != null)     query.setParameter("month", month);
    if (category != null)  query.setParameter("category", category);

    return query.getResultList().stream()
        .map(t -> new CrossSummary(
            t.get("department", String.class),
            t.get("year", Integer.class),
            t.get("month", Integer.class),
            t.get("category", String.class),
            t.get("totalAmount", BigDecimal.class),
            t.get("reportCount", Long.class)
        ))
        .toList();
}