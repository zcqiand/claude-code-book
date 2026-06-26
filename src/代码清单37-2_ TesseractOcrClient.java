@Component
public class TesseractOcrClient implements OcrClient {

    private final Tesseract tesseract;

    public TesseractOcrClient() {
        this.tesseract = new Tesseract();
        this.tesseract.setDatapath("/usr/share/tesseract-ocr/4.00/tessdata");
        this.tesseract.setLanguage("chi_sim+eng");          -- 中英文混合识别
    }

    @Override
    public OcrResult extractReceipt(File imageFile) {
        try {
            String raw = tesseract.doOCR(imageFile);
            return parseRawText(raw);                       -- 正则提取金额/日期
        } catch (TesseractException e) {
            throw new OcrException("OCR 识别失败: " + e.getMessage(), e);
        }
    }

    private OcrResult parseRawText(String raw) {
        BigDecimal amount = extractAmount(raw);            -- 正则: ¥\s*(\d+\.\d{2})
        LocalDate date = extractDate(raw);                  -- 正则: \d{4}-\d{2}-\d{2}
        String category = guessCategory(raw);               -- 启发式: 含"酒店"→ travel
        return new OcrResult(null, amount, category, date, null, raw);
    }
}