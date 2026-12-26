// @entry M00.F02.I01 — 成员列表（本页表格，tenantMembersListTenantUsers）
// @entry M00.F02.I02 — 创建成员（「邀请用户」弹窗，createTenantUser）
// …（中略）…
import {
  tenantMembersChangeTenantUserStatus,
  useTenantMembersAssignTenantMemberRoles,
  useTenantMembersCreateTenantUser,
  useTenantMembersDeleteTenantUser,
  useTenantMembersListTenantUsers,
  useTenantMembersUpdateTenantUser,
} from "@/api/endpoints/tenant-members/tenant-members";
// …（中略）…
  async function onCreate(values: Record<string, unknown>) {
    try {
      await createMut.mutateAsync({
        tenantId,
        data: values as unknown as CreateSysUserRequest,
      });
      setCreateOpen(false);
      usersQ.refetch();
      toast.success("用户已创建");
    } catch (err) {
      toast.error(`创建失败：${toApiError(err).message}`);
    }
  }