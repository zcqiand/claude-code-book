# 1. 后端 + postgres 启动（前端需要后端 OpenAPI）
docker compose up -d postgres backend

# 2. 同步 OpenAPI 类型
curl http://localhost:8080/v3/api-docs > frontend/openapi.json
npx openapi-typescript frontend/openapi.json -o frontend/src/api/types.ts

# 3. 前端 dev 模式
cd frontend
npm install
npm run dev
# 访问 http://localhost:5173

# 4. 测试 4 角色路由
# - 登录 employee@example.com / password  -> /employee
# - 登录 manager@example.com / password   -> /manager
# - 登录 finance@example.com / password   -> /finance
# - 登录 admin@example.com / password     -> /admin