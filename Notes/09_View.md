# Function Based View in Django

1.  ## When we create application then creates multiple files there is one file view - In This we write bussines logics.

2.  ## There are two way to create views in Django projects.
    1.  ### Function based view - Its's a python function that takes a web request and returns a web response(text, html, webpage, 404error, redirect one page to another page, xml document).
        1. ### Create First View:-

        ```python
        from django.http import HttpResponse

        # Create your views here.
        def myFunction(request):
         return HttpResponse('Hello Django')
        ```

    2.  ### Class bsed view -
