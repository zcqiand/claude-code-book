// src/api/legacy-client.ts（冻结版 v0.3.86-20260926，摘录）
apiClient.interceptors.request.use((config) => {
  if (!config.baseURL) config.baseURL = getApiBaseUrl() || "";
  if (currentToken) config.headers.set("Authorization", `Bearer ${currentToken}`);
  return config;
});
identityClient.interceptors.request.use((config) => {
  if (currentToken) config.headers.set("Authorization", `Bearer ${currentToken}`);
  return config;
});