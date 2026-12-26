      {/* —— M05.F01.I04 任务状态漏斗 —— */}
      <section data-fn="M05.F01.I04" data-testid="dashboard-funnel" className="space-y-3">
        <h2 className="text-base font-semibold">试验任务状态</h2>
        {stats ? (
          <FunnelChart counts={stats.funnelByStage} />
        ) : (
          <div className="text-sm text-slate-500">载入中…</div>
        )}
      </section>

      {/* —— M05.F01.I01 汇总表 —— */}
      <section
        data-fn="M05.F01.I01"
        data-testid="summary-table-section"
        className="space-y-3"
      >
        <h2 className="text-base font-semibold">试验报告汇总表</h2>