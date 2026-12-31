from django.test import SimpleTestCase
from django.urls import reverse


class AnaSayfaTests(SimpleTestCase):
    def test_acilir(self):
        yanit = self.client.get(reverse('kart:ana_sayfa'))
        self.assertContains(yanit, 'Semptoo')
        self.assertContains(yanit, '<html lang="tr">')
