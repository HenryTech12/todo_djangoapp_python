from django.urls import path,include
from . import views
urlpatterns = [
     path('todo/', views.todo_rest_api,name='todo_list'),
     path('todo/<int:pk>/',views.todo_rest_api, name='todo_detail'),
     path('todo/all',views.todo_all,name='todo_get_all')
]
