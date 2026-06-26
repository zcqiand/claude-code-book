@Service
@RequiredArgsConstructor
public class AnthropicOpinionClient implements OpinionModelClient {

    @Value("${anthropic.api-key}")   private String apiKey;
    @Value("${anthropic.model:claude-opus-4-7}") private String model;

    private final Anthropic client = Anthropic.builder()
        .apiKey(System.getenv("ANTHROPIC_API_KEY"))
        .build();

    @Override
    public String generate(String prompt) {
        Message response = client.messages().create(
            MessageCreateParams.builder()
                .model(model)
                .maxTokens(1024)
                .addUserMessage(prompt)
                .build()
        );
        return response.content().get(0).text().asString();
    }
}