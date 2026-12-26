  consumeCode(code: string): CodeEntry | undefined {
    this.evictCodes();
    const e = this.codes.get(code);
    if (e) this.codes.delete(code);
    return e;
  }

  putRefresh(token: string, e: Omit<RefreshEntry, "createdAt">): void {
    this.refreshTokens.set(token, { ...e, createdAt: Date.now() });
  }

  rotateRefresh(token: string): RefreshEntry | undefined {
    this.evictRefreshes();
    const e = this.refreshTokens.get(token);
    if (e) this.refreshTokens.delete(token);
    return e;
  }