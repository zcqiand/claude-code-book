  // body.grantType === "refresh_token"
  if (!body.refreshToken) {
    return NextResponse.json(
      { code: "INVALID_REQUEST", message: "refresh_token: 缺 refreshToken" },
      { status: 400 },
    );
  }
  const entry = oauthStore.rotateRefresh(body.refreshToken);
  if (!entry) {
    return NextResponse.json(
      { code: "INVALID_GRANT", message: "refreshToken 不存在或已被使用" },
      { status: 400 },
    );
  }
  const accessToken = await signToken({
    sub: entry.userId,
    tenant_id: entry.tenantId,
    scope: entry.scope,
  });
  const newRefresh = generateRefreshToken(entry.userId);