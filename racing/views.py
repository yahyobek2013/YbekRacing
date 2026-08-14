from django.shortcuts import render
def home(request):
    return render(request,"racing/index.html")
