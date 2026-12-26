  return (
    // @entry M05.F01.I02 — 仪表盘容器（包裹 I03/I04 + 汇总表）
    // @entry M05.F01.I06 — 仪表盘统计基础端点（ADR-0033 阶段二自 M05.F02.I01 改挂）
    <div className="space-y-6" data-fn="M05.F01.I02">
      {/* —— M05.F01.I03 核心指标卡 —— */}
      <section
        data-fn="M05.F01.I03"
        data-testid="dashboard-metrics"
        className="space-y-3"
      >
        <h2 className="text-base font-semibold">核心指标</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          <MetricCard
            testid="metric-today-tests"
            label="今日试验总数"
            value={stats?.todayTestCount ?? "—"}
            unit="项"
          />