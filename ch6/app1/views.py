from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.


#View Function 1
def home(request):
 return HttpResponse('Home page')

#View Function 2
def learn_django(request):
 return HttpResponse('Learn django...')

#View Function 3
def learn_python(request):
 return HttpResponse('<h1>Hello Python</ h1>')

#View Function 4
def learn_math(request):
 a = 10 + 10
 return HttpResponse(a)

#View Function 5
def learn_php(request):
 lang = '<h1>Hello PHP</ h1>'
 return HttpResponse(lang)

