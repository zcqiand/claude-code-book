@Component
@RequiredArgsConstructor
public class ReportSummaryJob {

    private final JdbcTemplate jdbc;

    @Scheduled(cron = "0 0 3 * * ?")                          -- 每天凌晨 3 点
    public void refreshMonthlySummary() {
        jdbc.execute("REFRESH MATERIALIZED VIEW CONCURRENTLY monthly_department_summary");
    }
}