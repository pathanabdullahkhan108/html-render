from django.shortcuts import render

# Create your views here.
def tab(request):
    return render(request,'tab.html')