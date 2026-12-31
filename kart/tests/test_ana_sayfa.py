from django.test import SimpleTestCase
from django.urls import reverse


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
        self.assertContains(self.client.get(reverse('kart:hikayeler')), 'Örnek hikâyeler')
