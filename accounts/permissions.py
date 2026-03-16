from rest_framework.permissions import BasePermission


class IsAdminOrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN"]
        )


class CanGetDriversByOrg(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "CHIEF", "OPERATOR"]
        )
