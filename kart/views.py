from django.http import Http404
from django.shortcuts import render

from .hikayeler import HIKAYE_BY_SLUG, HIKAYELER
from .kartlar import ALANLAR, KARTLAR
from .sorular import SORULAR


def _hikaye_bul(slug):
    try:
        return HIKAYE_BY_SLUG[slug]
    except KeyError:
        raise Http404('Hikâye bulunamadı.') from None


def ana_sayfa(request):
    return render(request, 'kart/ana_sayfa.html')


def hikayeler(request):
    return render(request, 'kart/hikayeler.html', {'hikayeler': HIKAYELER})


def hikaye(request, slug):
    return render(request, 'kart/hikaye.html', {'hikaye': _hikaye_bul(slug)})


def kart(request, slug):
    hikaye = _hikaye_bul(slug)
    kart = KARTLAR[slug]
    satirlar = [
        {'alan': alan, 'etiket': etiket, 'deger': kart[alan]} for alan, etiket in ALANLAR
    ]
    etiketler = dict(ALANLAR)
    sorular = [{**soru, 'etiket': etiketler[soru['alan']]} for soru in SORULAR[slug]]
    return render(
        request,
        'kart/kart.html',
        {'hikaye': hikaye, 'kart': kart, 'satirlar': satirlar, 'sorular': sorular},
    )
