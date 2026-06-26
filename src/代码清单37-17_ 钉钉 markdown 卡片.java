public void sendDingtalkApprovalCard(String webhookUrl, String managerName,
                                      Long reportId, String title, String amount) {
    Map<String, Object> payload = Map.of(
        "msgtype", "actionCard",
        "actionCard", Map.of(
            "title", "报销单待审批 #" + reportId,
            "text", "**报销单号**: #" + reportId + "\n\n" +
                    "**标题**: " + title + "\n\n" +
                    "**金额**: ¥" + amount + "\n\n" +
                    "请及时审批，48 小时未处理将自动催办。",
            "singleTitle", "立即审批",
            "singleURL", "https://expense.example.com/reports/" + reportId
        )
    );
    restTemplate.postForObject(webhookUrl, payload, String.class);
}