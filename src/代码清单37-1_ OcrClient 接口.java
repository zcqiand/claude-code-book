public interface OcrClient {
    OcrResult extractReceipt(File imageFile);
    default boolean supports(String mimeType) { return true; }
}

public record OcrResult(
    String vendor,                          -- 商家名称
    BigDecimal amount,                      -- 总金额
    String category,                        -- 费用类别枚举
    LocalDate date,                         -- 消费日期
    String invoiceNumber,                   -- 发票号码
    String rawText                          -- 原始识别文本（兜底）
) {}

@Configuration
public class OcrConfig {

    @Bean @Primary
    public OcrClient defaultOcrClient() {
        return new TesseractOcrClient();     -- 默认 Tesseract
    }

    @Bean @ConditionalOnProperty(name = "ocr.use-claude", havingValue = "true")
    public OcrClient claudeOcrClient() {
        return new ClaudeVisionOcrClient();   -- 启用 claude-opus-4-7 视觉
    }
}