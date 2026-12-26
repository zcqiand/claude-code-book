  return (
    // @entry M03.F01.I01
    // @entry M03.F01.I06
    <>
      <FlowStagePage
        title="接样管理"
        stage="receiving"
        submitLabel="提交"
        dataFn="M03.F01.I01"
        filterDataFn="M03.F01.I06"
        toolbar={toolbarAction}
        rowActions={rowActions}
      />