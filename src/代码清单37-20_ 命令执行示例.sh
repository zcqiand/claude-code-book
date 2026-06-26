docker compose up -d

# 1. 上传票据
curl -X POST http://localhost:8080/api/v1/reports/1/receipts \
  -H "Authorization: Bearer <employee-token>" \
  -F "file=@./test-invoice.jpg"

# 2. 验证 OCR 结果
docker compose exec postgres psql -U expense -d expense -c \
  "SELECT id, original_name, file_size, mime_type,
          LEFT(ocr_result, 100) AS ocr_preview
   FROM receipt WHERE report_id = 1;"

# 3. 验证通知日志（邮件/IM 失败也不抛异常）
docker compose logs backend | grep -i "notification\|notify"