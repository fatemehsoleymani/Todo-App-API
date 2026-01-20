from rest_framework import generics
from .models import Todo
from .serializers import TodoSerializers


class TodoList(generics.ListAPIView):
  queryset = Todo.objects.all()
  serializer_class = TodoSerializers


class TodoDetail(generics.RetrieveAPIView):
  queryset = Todo.objects.all()
  serializer_class = TodoSerializers
