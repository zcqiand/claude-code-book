private OpinionPayload parseAndValidate(String raw) {
    int maxAttempts = 2;
    for (int attempt = 0; attempt < maxAttempts; attempt++) {
        try {
            String json = stripCodeBlock(raw);
            JsonNode node = objectMapper.readTree(json);
            String summary = node.get("summary").asText();
            String risk = node.get("risk_level").asText();
            String suggestion = node.get("suggestion").asText();
            int promptTokens = node.has("prompt_tokens") ? node.get("prompt_tokens").asInt() : 0;
            int completionTokens = node.has("completion_tokens") ? node.get("completion_tokens").asInt() : 0;
            return new OpinionPayload(summary, risk, suggestion, promptTokens, completionTokens);
        } catch (Exception e) {
            if (attempt == maxAttempts - 1) {
                // 失败时降级为人工审核
                return OpinionPayload.fallback("LLM 生成失败，需人工复核: " + raw);
            }
            // 修复 prompt 让 claude 重新生成
            raw = modelClient.generate(repairPrompt(raw, e));
        }
    }
    throw new OpinionGenerationException("超过最大重试次数");
}