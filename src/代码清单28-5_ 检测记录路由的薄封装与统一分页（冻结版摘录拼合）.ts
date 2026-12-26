// src/app/api/test-records/route.ts（冻结版 v0.3.86-20260926，摘录拼合）
export async function GET(req: Request) {
  // @entry M03.F03.I08
  const auth = requireTenant(req);
  if (auth instanceof NextResponse) return auth;
  const url = qp(req);
  const sampleId = url.get("sampleId");
  // ……（中略：按样品与回执单参数过滤记录）
  return NextResponse.json(
    pageOf(items, num(url.get("page"), 1), num(url.get("pageSize"), 20)),
  );
}

export async function POST(req: Request) {
  // @entry M03.F03.I09
  const auth = requireTenant(req);
  if (auth instanceof NextResponse) return auth;
  const body = (await req.json().catch(() => ({}))) as Record<string, unknown>;
  const newRec = {
    id: `TR-${Date.now().toString(36)}`,
    // ……（中略：样品、检测项目、结果等字段）
    ...body,
    tenantId: auth.tenantId,
  };
  testRecords.push(newRec as never);
  return NextResponse.json(newRec, { status: 201 });
}