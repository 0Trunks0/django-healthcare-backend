from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the owner of the object.
        return obj.created_by == request.user

class IsPatientOwner(permissions.BasePermission):
    """
    Custom permission to only allow patient owners to access patient data.
    """

    def has_object_permission(self, request, view, obj):
        # For Patient model
        if hasattr(obj, 'created_by'):
            return obj.created_by == request.user
        
        # For PatientDoctorMapping model
        if hasattr(obj, 'patient'):
            return obj.patient.created_by == request.user
        
        return False

