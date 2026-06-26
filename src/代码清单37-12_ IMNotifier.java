@Service
public class IMNotifier {

    @Value("${im.dingtalk.webhook-url:}") private String dingtalkUrl;
    @Value("${im.slack.webhook-url:}") private String slackUrl;

    private final RestTemplate restTemplate;

    public void sendDingtalk(String title, String text) {
        if (dingtalkUrl.isBlank()) return;
        Map<String, Object> payload = Map.of(
            "msgtype", "markdown",
            "markdown", Map.of("title", title, "text", text)
        );
        try {
            restTemplate.postForObject(dingtalkUrl, payload, String.class);
        } catch (Exception e) {
            log.warn("钉钉通知失败: {}", e.getMessage());         -- 通知失败不阻塞主流程
        }
    }
}