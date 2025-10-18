from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')
    
def portfolio_details(request):
    return render(request, 'portfolio-details.html')
