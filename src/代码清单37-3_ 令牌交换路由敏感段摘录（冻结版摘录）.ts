    await db.delete(oauthCode).where(eq(oauthCode.id, row.id));
    const accessToken = await signToken({
      sub: row.userId,
      tenant_id: row.tenantId,
      scope: row.scope ?? undefined,
    });
    const refreshToken = generateRefreshToken(row.userId);
    oauthStore.putRefresh(refreshToken, {
      clientId: row.clientId,
      userId: row.userId,
      tenantId: row.tenantId,
      scope: row.scope ?? "",
    });