from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from apps.cursos.models import Curso

from .serializers import CursoSerializer


@api_view(['GET', 'POST'])
def curso_lista(request):
    if request.method == 'GET':
        cursos = Curso.objects.select_related('categoria').order_by('codigo')
        serializer = CursoSerializer(cursos, many=True, context={'request': request})
        return Response(serializer.data)

    serializer = CursoSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def curso_detalle(request, pk):
    curso = get_object_or_404(Curso.objects.select_related('categoria'), pk=pk)

    if request.method == 'GET':
        return Response(CursoSerializer(curso, context={'request': request}).data)

    if request.method in ('PUT', 'PATCH'):
        serializer = CursoSerializer(
            curso,
            data=request.data,
            partial=(request.method == 'PATCH'),
            context={'request': request},
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    curso.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)