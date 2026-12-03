from rest_framework import serializers

from apps.cursos.models import Curso


class CursoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = Curso
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 'precio', 'cupos',
            'estado', 'imagen', 'vigente', 'categoria', 'categoria_nombre',
            'fecha_creacion',
        ]
        read_only_fields = ['id', 'imagen', 'fecha_creacion']

    def validate_codigo(self, value):
        value = value.strip().upper()
        repetido = Curso.objects.filter(codigo__iexact=value)
        if self.instance:
            repetido = repetido.exclude(pk=self.instance.pk)
        if repetido.exists():
            raise serializers.ValidationError('Ya existe un curso con ese código.')
        return value