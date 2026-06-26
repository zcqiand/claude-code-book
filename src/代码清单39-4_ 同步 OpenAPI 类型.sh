# 后端启动后，从 /v3/api-docs 下载 OpenAPI JSON
curl http://localhost:8080/v3/api-docs > frontend/openapi.json

# 用 openapi-typescript 生成 TypeScript 类型
npx openapi-typescript frontend/openapi.json -o frontend/src/api/types.ts