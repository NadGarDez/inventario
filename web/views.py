from django.http import HttpResponse

# Create your views here.
def index(request):
    message = 'hello world'
    return HttpResponse(content=message)

def products(request):
    message = 'products'
    return HttpResponse(message)

def search(request):
    message = 'search'
    return HttpResponse(message)


def selling(request):
    message = 'selling'
    return HttpResponse(message)


def reports(request):
    message = 'reports'
    return HttpResponse(message)
