# 1. 跑所有测试
./mvnw test
# 预期: 所有测试通过, 0 failures

# 2. 启动 dev 环境
SPRING_PROFILES_ACTIVE=dev docker compose up -d

# 3. 跑 Testcontainers 集成测试（CI 模拟）
./mvnw verify -P integration-test
# 预期: 真实 PostgreSQL 容器启动 + 集成测试通过

# 4. 模拟 CI: GitHub Actions 本地跑
act -j backend
act -j frontend
# 预期: backend job 通过 + frontend job 通过