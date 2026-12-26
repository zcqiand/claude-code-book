function readSigningKey(): Uint8Array {
  const key = process.env.JWT_SIGNING_KEY;
  if (!key || key.length < 32) {
    throw new Error(
      "JWT_SIGNING_KEY is missing or shorter than 32 bytes. Set env (see .env.example + ADR-0009).",
    );
  }
  return new TextEncoder().encode(key);
}

// ADR-0019：issuer/audience/ttl 缺失 throw，不允许 fallback 到 "saas-identity-platform" / 3600 字面。
function readIssuer(): string {
  const v = process.env.JWT_ISSUER;
  if (!v) {
    throw new Error(
      "JWT_ISSUER env is required (ADR-0019 禁字面默认值). Set in .env.local (dev) or env (prod).",
    );
  }
  return v;
}