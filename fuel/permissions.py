class IsAdmin:
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role == "ADMIN"
        )


class IsOperatorOrDriver:
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["OPERATOR", "DRIVER"]
        )


class CanViewFuelLogs:
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "CHIEF", "OPERATOR"]
        )
