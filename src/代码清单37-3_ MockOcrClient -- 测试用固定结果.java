@Component
@Profile("test")
public class MockOcrClient implements OcrClient {

    @Override
    public OcrResult extractReceipt(File imageFile) {
        return new OcrResult(
            "北京快捷酒店",
            new BigDecimal("458.00"),
            "travel",
            LocalDate.of(2025, 1, 15),
            "INV-2025-001",
            "北京快捷酒店 住宿费 458.00 2025-01-15"
        );
    }
}