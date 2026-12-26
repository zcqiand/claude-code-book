import {
  useTenantRolesCreateSysRole,
  useTenantRolesDeleteSysRole,
  useTenantRolesListSysRoles,
  useTenantRolesUpdateSysRole,
} from "@/api/endpoints/tenant-roles/tenant-roles";
// …（中略）…
  async function onCreate(values: Record<string, unknown>) {
    try {
      await createMut.mutateAsync({
        tenantId,
        data: { ...(values as unknown as CreateSysRoleRequest), clientId: "saas-console" },
      });
      setCreateOpen(false);
      list.refetch();
      toast.success("角色已创建");
    } catch (err) {
      toast.error(`创建失败：${toApiError(err).message}`);
    }
  }
// …（中略）…
        actions={
          <Button data-fn="M00.F03.I02" onClick={() => setCreateOpen(true)}>
            新建角色
          </Button>
        }