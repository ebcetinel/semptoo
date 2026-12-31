from django.test import SimpleTestCase
from django.urls import reverse

from kart.hikayeler import HIKAYELER
from kart.kartlar import ALANLAR, KARTLAR
from kart.ozet import EN_UZUN
from kart.sorular import SORULAR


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

    def test_hikaye(self):
        for hikaye in HIKAYELER:
            yanit = self.client.get(reverse('kart:hikaye', args=[hikaye['slug']]))
            self.assertContains(yanit, hikaye['metin'])
            self.assertContains(yanit, 'Bu bir demodur')
            self.assertNotContains(yanit, '<textarea')

    def test_kart(self):
        for hikaye in HIKAYELER:
            with self.subTest(slug=hikaye['slug']):
                yanit = self.client.get(reverse('kart:kart', args=[hikaye['slug']]))
                self.assertContains(yanit, KARTLAR[hikaye['slug']]['sikayet'])
                self.assertContains(yanit, 'Bu bir demodur')
                # Düzeltmeler gönderilemesin: form yok, alanların adı yok.
                self.assertNotContains(yanit, '<form')
                self.assertNotContains(yanit, ' name="alan')

    def test_bos_alan(self):
        yanit = self.client.get(reverse('kart:kart', args=['diz-agrisi']))
        self.assertContains(yanit, '<dd data-goster="siklik_sure">Belirtilmedi</dd>', html=True)

    def test_kart_verisi(self):
        self.assertEqual(set(KARTLAR), {hikaye['slug'] for hikaye in HIKAYELER})
        beklenen = {alan for alan, _ in ALANLAR} | {'kendi_sozleri'}
        for hikaye in HIKAYELER:
            kart = KARTLAR[hikaye['slug']]
            self.assertEqual(set(kart), beklenen)
            self.assertIn(kart['kendi_sozleri'], hikaye['metin'])

    def test_sorular(self):
        self.assertEqual(set(SORULAR), set(KARTLAR))
        for slug, sorular in SORULAR.items():
            yanit = self.client.get(reverse('kart:kart', args=[slug]))
            alanlar = [soru['alan'] for soru in sorular]
            self.assertEqual(len(alanlar), len(set(alanlar)))
            for soru in sorular:
                self.assertIn(soru['soru'], [s['soru'] for s in yanit.context['sorular']])
                for _, metin in soru['yanitlar']:
                    with self.subTest(slug=slug, metin=metin):
                        # Yanıt eklenince satır düzeltme kutusuna ve PDF'e sığmalı.
                        satir = f"{KARTLAR[slug][soru['alan']]}, {metin}"
                        self.assertLessEqual(len(satir), EN_UZUN)

    def test_alinti_metinde_gecer(self):
        for hikaye in HIKAYELER:
            self.assertIn(hikaye['alinti'], hikaye['metin'])

    def test_guvenlik_basligi(self):
        slug = HIKAYELER[0]['slug']
        for adres in (
            reverse('kart:ana_sayfa'),
            reverse('kart:hikayeler'),
            reverse('kart:hikaye', args=[slug]),
            reverse('kart:kart', args=[slug]),
        ):
            yanit = self.client.get(adres)
            self.assertIn("default-src 'none'", yanit['Content-Security-Policy'])
            # Başlık satır içi stili engeller, şablona eklenirse görünüm bozulur.
            self.assertNotContains(yanit, 'style="')

    def test_olmayan_hikaye(self):
        self.assertEqual(self.client.get('/hikayeler/yok/').status_code, 404)
