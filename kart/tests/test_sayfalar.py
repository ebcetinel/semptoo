from django.test import SimpleTestCase
from django.urls import reverse

from kart.hikayeler import HIKAYELER


class SayfaTests(SimpleTestCase):
    def test_ana_sayfa(self):
        yanit = self.client.get(reverse('kart:ana_sayfa'))
        self.assertContains(yanit, 'Örnek bir hikâye seç')
        self.assertContains(yanit, reverse('kart:hikayeler'))
        self.assertContains(yanit, 'Bu bir demodur')
        self.assertContains(yanit, 'tel:112')
        # Demoda ziyaretçiden metin alınmaz, yazı tipleri dışarıdan gelmez.
        self.assertNotContains(yanit, '<textarea')
        self.assertNotContains(yanit, 'googleapis')

    def test_hikayeler(self):
        yanit = self.client.get(reverse('kart:hikayeler'))
        for hikaye in HIKAYELER:
            self.assertContains(yanit, hikaye['baslik'])
            self.assertContains(yanit, reverse('kart:hikaye', args=[hikaye['slug']]))

    def test_her_ekran(self):
        for hikaye in HIKAYELER:
            for ad in ('hikaye', 'kart'):
                with self.subTest(ad=ad, slug=hikaye['slug']):
                    yanit = self.client.get(reverse(f'kart:{ad}', args=[hikaye['slug']]))
                    self.assertContains(yanit, 'Bu bir demodur')
                    self.assertNotContains(yanit, '<textarea')
                    self.assertNotContains(yanit, '<input')

    def test_alinti_metinde_gecer(self):
        for hikaye in HIKAYELER:
            self.assertIn(hikaye['alinti'], hikaye['metin'])

    def test_olmayan_hikaye(self):
        self.assertEqual(self.client.get('/hikayeler/yok/').status_code, 404)
