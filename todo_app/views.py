from django.shortcuts import render
from .models import Todo
from .serializer import TodoSerializer
from django.http import HttpResponse, JsonResponse
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

@csrf_exempt
def todo_rest_api(request,pk=None):
    
  
    
    if request.method == 'GET':
        try:
            data = Todo.objects.get(pk=pk)
            serializer = TodoSerializer(data)
        except Todo.DoesNotExist:
            return HttpResponse(status=404)
        return JsonResponse(serializer.data, safe=False)
    elif request.method == 'POST' and pk is None:
        request_data = JSONParser().parse(request)
        serializer = TodoSerializer(data=request_data)
        
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.validated_data)
        else:
            return JsonResponse(serializer.errors, status=400)
    if request.method == 'DELETE':
        todo_data = Todo.objects.get(pk=pk)
        todo_data.delete()
        return HttpResponse(status=204)
    

@csrf_exempt
def todo_all(request):
    if request.method == 'GET':
        todo_list = Todo.objects.all()
        serializer = TodoSerializer(todo_list, many=True)
        return JsonResponse(serializer.data,safe=False)