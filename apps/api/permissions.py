from rest_framework.permissions import SAFE_METHODS, BasePermission


class PermisosDeCurso(BasePermission):
    """Leer: cualquier autenticado. Escribir: exige el permiso del modelo."""

    acciones = {'POST': 'add', 'PUT': 'change', 'PATCH': 'change', 'DELETE': 'delete'}

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        accion = self.acciones.get(request.method)
        return bool(accion and request.user.has_perm(f'cursos.{accion}_curso'))