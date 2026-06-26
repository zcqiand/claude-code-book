// 反例: 每次测试方法启停容器（20 个测试 = 20 次启动）
@Container
PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

// 正例: 整个测试类共享一个容器（20 个测试 = 1 次启动）
@Container
static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");