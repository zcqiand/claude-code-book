# 开发环境
SPRING_PROFILES_ACTIVE=dev ./mvnw spring-boot:run

# 测试环境
SPRING_PROFILES_ACTIVE=test ./mvnw test

# 生产环境
SPRING_PROFILES_ACTIVE=prod \
  SPRING_DATASOURCE_URL=jdbc:postgresql://db.prod.example.com/expense \
  SPRING_DATASOURCE_USERNAME=expense \
  SPRING_DATASOURCE_PASSWORD=$DB_PASSWORD \
  DINGTALK_WEBHOOK_URL=https://oapi.dingtalk.com/robot/send?access_token=xxx \
  ANTHROPIC_API_KEY=sk-ant-xxx \
  java -jar backend/target/expense-1.0.0.jar