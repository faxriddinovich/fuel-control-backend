class CanViewTripSheets:
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role in ["ADMIN", "SUPER_ADMIN", "CHIEF", "OPERATOR", "DRIVER"]
        )


class IsOperator:
    def has_permission(self, request, view):
        return (
                request.user
                and request.user.is_authenticated
                and request.user.role == "OPERATOR"
        )
