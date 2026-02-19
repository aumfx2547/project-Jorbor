from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "index.html")

def form(request):
    return render(request, "form.html")

def doc(request):
    return render(request, "doc.html")

def verify(request):
    return render(request, "verify.html")