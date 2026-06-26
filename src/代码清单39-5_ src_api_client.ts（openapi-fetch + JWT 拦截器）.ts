import createClient from "openapi-fetch";
import type { paths } from "./types";

const client = createClient<paths>({
  baseUrl: import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8080",
});

// JWT 拦截器：每个请求自动加 Authorization header
client.use({
  async onRequest({ request }) {
    const token = localStorage.getItem("jwt");
    if (token) {
      request.headers.set("Authorization", `Bearer ${token}`);
    }
    return request;
  },
  async onResponse({ response }) {
    if (response.status === 401) {
      // token 过期或无效 -- 跳转登录
      localStorage.removeItem("jwt");
      window.location.href = "/login";
    }
    return response;
  },
});

export default client;