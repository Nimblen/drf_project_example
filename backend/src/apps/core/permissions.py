from rest_framework import permissions


class ViewSetDynamicPermission(permissions.BasePermission):
    """
    Global permission check for access for actions by role.
    """

    def has_permission(self, request, view):
        user = request.user
        if user.id is None:
            return False
        
        view_action = view.action
        # to indicate that partial update is also update and prevent duplication
        if view.action == "partial_update":
            view_action = "update"

        action_name = f"{view.start_name}_{view_action}"
        if user.role is None:
            return False

        if user.role.actions.filter(
            is_active=True,
            name=action_name,
            organization_types__contains=[user.organization_type],
        ).exists():
            return True

        return False
