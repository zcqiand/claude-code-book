import { useState } from "react";
import client from "../api/client";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    const { data, error } = await client.POST("/api/v1/auth/login", {
      body: { email, password },
    });
    if (error) { alert("登录失败"); return; }
    localStorage.setItem("jwt", data.token);
    navigate(`/${data.role.toLowerCase()}`);
  };

  return (
    <form onSubmit={submit}>
      <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <button type="submit">登录</button>
    </form>
  );
}