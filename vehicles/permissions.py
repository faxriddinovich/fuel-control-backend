from rest_framework.permissions import BasePermission


class IsAdminOrDriver(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "DRIVER"]
        )


class CreateOrUpdateCarPermission(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "DRIVER", "OPERATOR"]
        )

class IsOrgStuff(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user
            and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "CHIEF","OPERATOR"]
        )