        {editing && tab === "assocStandard" && resource === "objects" && (
          // @entry M06.F01.I05 关联检测依据(role=TESTING) / 关联判定依据(role=JUDGMENT)
          <AssociationManager
            ariaLabel="关联检测标准"
            endpoint="/inspection-object-standards"
            parentParam="inspectionObjectCode"
            parentCode={String((editing as Record<string, unknown>).code ?? "")}
            targetLabel="检测标准"
            targetEndpoint="/inspection-standards"
            targetParam="inspectionStandardCode"
            targetValueKey="code"
            targetTextKey="name"
            targetExtraTextKey="code" // 显示 name · code（「通用硅酸盐水泥 · GB 175-2023」）
            extraFields={[
              {
                name: "role",
                label: "标准性质",
                type: "select",
                options: ["TESTING", "JUDGMENT"],
                valueLabels: { TESTING: "检测依据", JUDGMENT: "判定依据" },
                groupBy: true, // 按 role 分组显示（"检测依据" / "判定依据" 各自一段）
              },
            ]}
            fnId="M06.F01.I05"
          />
        )}
        {editing && tab === "assocParameter" && resource === "objects" && (
          // @entry M06.F02.I14 关联检测参数（项目↔参数多对多，含资质级别）
          // prefilter 设计：项目上下文天然按 inspectionObjectCode 过滤参数列表，与"先选检测项目→过滤参数"等效；
          // 故未启用组件层 prefilter。详见 REQ-2026-011 §「没把握的地方」#5。
          <AssociationManager
            ariaLabel="关联检测参数"
            endpoint="/inspection-object-parameters"
            parentParam="inspectionObjectCode"
            parentCode={String((editing as Record<string, unknown>).code ?? "")}
            targetLabel="检测参数"
            targetEndpoint="/inspection-parameters"
            targetParam="inspectionParameterCode"
            targetValueKey="code"
            targetTextKey="name"
            targetExtraTextKey="unit" // 显示 name · unit（「凝结时间 · min」）
            extraFields={[
              {
                name: "qualificationLevel",
                label: "资质级别",
                type: "select",
                options: ["QUALIFIED", "RESTRICTED"],
                valueLabels: { QUALIFIED: "必备", RESTRICTED: "可选" },
                rowPrefix: { QUALIFIED: "*", RESTRICTED: "" },
              },
            ]}
            fnId="M06.F02.I14"
          />
        )}