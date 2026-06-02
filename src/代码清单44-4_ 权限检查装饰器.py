
from typing import Callable

class PermissionDeniedError(Exception):
    """权限不足异常"""
    pass

def require_permission(permission: Permission):
    """装饰器：检查当前用户是否拥有指定权限"""
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(current_user, *args, **kwargs):
            user_perms = ROLE_PERMISSIONS.get(current_user.role, set())
            if permission not in user_perms:
                raise PermissionDeniedError(
                    f"用户 {current_user.name}（角色：{current_user.role.value}）"
                    f"没有 {permission.value} 权限"
                )
            return func(current_user, *args, **kwargs)
        return wrapper
    return decorator

def require_owner_or_permission(
    permission: Permission,
    owner_id_getter: Callable = None
):
    """装饰器：资源所有者或有指定权限均可通过"""
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(current_user, *args, **kwargs):
            user_perms = ROLE_PERMISSIONS.get(current_user.role, set())
            # 管理员始终通过
            if permission in user_perms:
                return func(current_user, *args, **kwargs)
            # 资源所有者检查
            if owner_id_getter:
                resource_owner_id = owner_id_getter(*args, **kwargs)
                if current_user.id == resource_owner_id:
                    return func(current_user, *args, **kwargs)
            raise PermissionDeniedError(
                f"用户 {current_user.name} 无权访问此资源"
            )
        return wrapper
    return decorator