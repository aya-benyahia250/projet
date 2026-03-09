from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    """Autorise uniquement les utilisateurs avec role=ADMIN."""

    message = "Accès réservé aux administrateurs."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'ADMIN'
        )


class IsSuperuserOrAdmin(BasePermission):
    """Autorise les superusers Django ou les users avec role=ADMIN.
    Utilisé pour bloquer l'inscription publique sur /auth/users/.
    """

    message = "Inscription publique désactivée."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.is_superuser or request.user.role == 'ADMIN'