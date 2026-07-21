from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def get_students(request):
    students = [
        {'id': 1, 'name': "Jess", 'age': 25}
    ]
    return HttpResponse(students)