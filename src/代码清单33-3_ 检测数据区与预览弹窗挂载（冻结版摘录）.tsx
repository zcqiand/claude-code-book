      {/* 样品信息 + 检测数据 */}
      <ReceiptDetail receiptId={receipt.id} categoryCode={receipt.categoryCode} />

      {previewOpen && (
        <ReportPreviewModal
          open
          receipt={receipt}
          onClose={() => setPreviewOpen(false)}
        />
      )}