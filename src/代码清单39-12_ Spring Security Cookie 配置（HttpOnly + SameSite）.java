http.csrf(csrf -> csrf.disable())                   // JWT + SameSite 已防 CSRF, 关掉传统 token
  .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
  .addFilterBefore(jwtFilter, UsernamePasswordAuthenticationFilter.class);

// 登录成功后下发 cookie（替代 localStorage）
ResponseCookie cookie = ResponseCookie.from("refresh_token", refreshToken)
    .httpOnly(true)                                  // 关键: JS 读不到
    .secure(true)                                    // 仅 HTTPS 传输
    .sameSite("Strict")                              // 防 CSRF
    .path("/api/v1/auth")                            // 仅鉴权路径带 cookie
    .maxAge(Duration.ofDays(7))
    .build();
response.addHeader(HttpHeaders.SET_COOKIE, cookie.toString());