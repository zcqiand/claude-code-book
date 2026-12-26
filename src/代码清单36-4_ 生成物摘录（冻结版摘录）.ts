// …（中略）…
export const tenantMembersListTenantUsers = (
  tenantId: string,
  params?: TenantMembersListTenantUsersParams,
  options?: AxiosRequestConfig,
): Promise<AxiosResponse<TenantMembersListTenantUsers200>> => {
  return axios.get(`/api/v1/tenants/${tenantId}/members`, {
    ...options,
    params: { ...params, ...options?.params },
  });
};