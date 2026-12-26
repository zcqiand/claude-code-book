// orval config (in nextjs 仓) — generates TS api-client from shared's OpenAPI.yaml.
//
// Source contract lives in shared 仓 at ../saas-identity-platform-shared/generated/openapi/openapi.yaml.
export default defineConfig({
  saas: {
    input: "../saas-identity-platform-shared/generated/openapi/openapi.yaml",
    output: {
      mode: "tags-split",
      target: "./src/api/endpoints/",
// …（中略）…
      clean: ["./src/api/endpoints/"],
      client: "react-query",