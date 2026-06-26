@Component
@ConditionalOnProperty(name = "ocr.use-claude", havingValue = "true")
public class ClaudeVisionOcrClient implements OcrClient {

    private final Anthropic client = Anthropic.builder()
        .apiKey(System.getenv("ANTHROPIC_API_KEY"))
        .build();

    @Override
    public OcrResult extractReceipt(File imageFile) {
        byte[] bytes = readFile(imageFile);
        String base64 = Base64.getEncoder().encodeToString(bytes);
        String prompt = """
            请识别这张发票并以 JSON 格式返回:
            {"vendor": "商家名称", "amount": 数字(总金额), "category": "travel/meal/office/transport/other", "date": "YYYY-MM-DD", "invoice_number": "发票号码"}
            如果某字段无法识别，填 null。
            """;

        Message response = client.messages().create(
            MessageCreateParams.builder()
                .model("claude-opus-4-7")
                .maxTokens(1024)
                .addUserMessage(List.of(
                    ContentBlock.ofImage(MediaType.IMAGE_JPEG, base64),
                    ContentBlock.ofText(prompt)
                ))
                .build()
        );
        String raw = response.content().get(0).text().asString();
        return parseJson(raw);                                -- 同样有验证-修复循环
    }
}