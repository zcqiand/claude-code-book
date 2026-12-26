                  <button
                    onClick={() => navigate.push(`/receipts/${r.id}`)}
                    data-fn={viewDataFn}
                    className="px-2 py-1 text-gray-600 hover:underline"
                  >
                    查看详情
                  </button>
                  {rowActions?.(r, refresh)}
                  {allowSubmit && (
                    <button
                      disabled={processing}
                      onClick={() => runFlow("submit", [r.id])}
                      data-fn={actionDataFn}
                      className="px-2 py-1 text-blue-600 hover:underline"
                    >
                      {finalSubmitLabel}
                    </button>
                  )}