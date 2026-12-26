        <Button
          variant="outline"
          size="sm"
          className="gap-2"
          data-testid="tenant-switcher"
          data-fn="M00.F02.I01"
        >
          <Building2 className="h-4 w-4 text-slate-500" />
          <span className="font-medium">{current ? current.name : "选择租户"}</span>
// ……（后略）