from django.http import HttpResponse

# Create your views here.
def index(request):
    message = 'hello world'
    return HttpResponse(content=message)
