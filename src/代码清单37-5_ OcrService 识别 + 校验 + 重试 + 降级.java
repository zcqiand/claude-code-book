@Service
@RequiredArgsConstructor
public class OcrService {

    private final OcrClient ocrClient;
    private final ReceiptRepository receiptRepo;

    @Transactional
    public OcrResult extractWithRetry(File imageFile, String mimeType) {
        // 1. 第一次识别
        OcrResult result = ocrClient.extractReceipt(imageFile);

        // 2. 校验: 金额不能为空 / 日期不能为空 / 类别必须匹配枚举
        if (isValid(result)) {
            return result;
        }

        // 3. 校验失败 -- 重试一次 (切到 Claude 视觉)
        OcrClient fallback = shouldUseClaude(result)
            ? new ClaudeVisionOcrClient()
            : ocrClient;
        try {
            result = fallback.extractReceipt(imageFile);
        } catch (Exception e) {
            log.warn("OCR 重试仍失败: {}", e.getMessage());
        }

        // 4. 重试仍失败 -- 标记为待人工复核
        if (!isValid(result)) {
            result = OcrResult.fallback("OCR 识别失败，需人工复核", result.rawText());
        }
        return result;
    }

    private boolean isValid(OcrResult r) {
        if (r.amount() == null) return false;                 -- 金额必须识别
        if (r.date() == null) return false;                   -- 日期必须识别
        if (r.category() != null && !ExpenseCategory.isValid(r.category())) {
            return false;                                     -- 类别必须在白名单
        }
        return true;
    }

    private boolean shouldUseClaude(OcrResult r) {
        // 金额 / 日期至少一个为空 -- 切到 Claude
        return r.amount() == null || r.date() == null;
    }
}