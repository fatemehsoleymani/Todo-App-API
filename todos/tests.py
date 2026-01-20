from django.test import TestCase
from .models import Todo
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

class TodoModelTest(TestCase):

  
  @classmethod
  def setUpTestData(cls):
    cls.todo = Todo.objects.create(
      title = 'first todo title',
      body = 'first todo body',
    )

  def test_todo_model_content(self):
    self.assertEqual(self.todo.title, 'first todo title')
    self.assertEqual(self.todo.body, 'first todo body')
    self.assertEqual(str(self.todo), "first todo title")


  def test_api_list_view(self):
    response = self.client.get(reverse("todo_list"))
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(Todo.objects.count(), 1)
    self.assertContains(response, self.todo)

  def test_api_detail_view(self):
    response = self.client.get(
      reverse("todo_detail", kwargs={"pk": self.todo.id}), format = "json"
      )
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(Todo.objects.count(), 1)
    self.assertContains(response, "first todo title")