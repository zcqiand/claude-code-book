@Service
@RequiredArgsConstructor
public class ReportService {

    private final EntityManager em;

    public List<DepartmentSummary> summaryByDepartment() {
        String jpql = """
            SELECT u.department AS department,
                   COALESCE(SUM(er.amount), 0) AS totalAmount,
                   COUNT(er.id) AS reportCount
            FROM ExpenseReport er
            JOIN User u ON er.submitterId = u.id
            WHERE er.status = :paidStatus
            GROUP BY u.department
            ORDER BY totalAmount DESC
            """;
        return em.createQuery(jpql, Tuple.class)
            .setParameter("paidStatus", ExpenseStatus.PAID)
            .getResultList()
            .stream()
            .map(t -> new DepartmentSummary(
                t.get("department", String.class),
                t.get("totalAmount", BigDecimal.class),
                t.get("reportCount", Long.class)
            ))
            .toList();
    }
}

public record DepartmentSummary(
    String department,
    BigDecimal totalAmount,                   -- BigDecimal 不用 Float（财务系统铁律）
    Long reportCount
) {}