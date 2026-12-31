from django.shortcuts import render


def ana_sayfa(request):
    return render(request, 'kart/ana_sayfa.html')


def hikayeler(request):
    return render(request, 'kart/hikayeler.html')
