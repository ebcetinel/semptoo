import json

from django.test import SimpleTestCase

from kart.ozet import ALAN_ACIKLAMALARI, EN_UZUN, OzetHatasi, denetle


class DenetleTests(SimpleTestCase):
    metin = 'Üç gündür başım ağrıyor. Ateşim yok.'

    def ham(self, **alanlar):
        kart = dict.fromkeys(ALAN_ACIKLAMALARI, '') | {'sikayet': 'Baş ağrısı'} | alanlar
        return json.dumps(kart)

    def test_birebir_soz_kalir(self):
        kart = denetle(self.ham(kendi_sozleri='Ateşim yok.'), self.metin)
        self.assertEqual(kart['kendi_sozleri'], 'Ateşim yok.')

    def test_uydurma_soz_silinir(self):
        kart = denetle(self.ham(kendi_sozleri='Ateşim hiç yok.'), self.metin)
        self.assertEqual(kart['kendi_sozleri'], '')

    def test_bozuk_yanit(self):
        bozuklar = [
            None,
            'özür dilerim',
            '[]',
            '{"sikayet": "Baş ağrısı"}',
            self.ham(sikayet=''),
            self.ham(artiran=None),
            self.ham(artiran='a' * (EN_UZUN + 1)),
            self.ham(teshis='Migren'),
        ]
        for ham in bozuklar:
            with self.subTest(ham=ham), self.assertRaises(OzetHatasi) as hata:
                denetle(ham, self.metin)
            self.assertNotIn('ağrı', str(hata.exception))
