// 反例: 用完整镜像, 拉取 30 秒
new PostgreSQLContainer<>("postgres:16")

// 正例: alpine 镜像, 拉取 5 秒
new PostgreSQLContainer<>("postgres:16-alpine")