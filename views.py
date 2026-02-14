from django.shortcuts import render

def index(request):
    return render(request, 'paie/gestion_paie.html')