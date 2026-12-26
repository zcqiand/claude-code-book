  return (
    <div className="space-y-4" data-fn="M03.F09.I02">
      {/* 接样信息 —— 顺序与表单一致 */}
      <div className="bg-white rounded shadow p-4">
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-base font-semibold text-gray-700">详情信息</h3>
          <div className="flex items-center gap-2">
            <button
              data-fn="M03.F09.I03"
              onClick={() => setPreviewOpen(true)}
              className="px-3 py-1 text-sm text-blue-600 hover:text-blue-700 border border-blue-300 rounded"
            >
              报告预览
            </button>
            <button
              onClick={() => window.history.back()}
              className="px-3 py-1 text-sm text-gray-500 hover:text-gray-700 border rounded"
            >
              关闭