import json
import os
from concurrent.futures import ThreadPoolExecutor

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from kart.hikayeler import HIKAYE_BY_SLUG
from kart.kartlar import KART_DOSYASI, KARTLAR
from kart.ozet import MODEL, ozetle


def _anahtar():
    if os.environ.get('GEMINI_API_KEY'):
        return os.environ['GEMINI_API_KEY']
    dosya = settings.BASE_DIR / '.env'
    if dosya.exists():
        for satir in dosya.read_text(encoding='utf-8-sig').splitlines():
            ad, _, deger = satir.partition('=')
            if ad.strip() == 'GEMINI_API_KEY' and deger.strip():
                return deger.strip()
    raise CommandError('GEMINI_API_KEY bulunamadı. .env dosyasına ekleyin.')


class Command(BaseCommand):
    help = 'Demo hikâyelerinin kartlarını yapay zekâ ile üretir. Sonuç elle kontrol edilmelidir.'

    def add_arguments(self, parser):
        parser.add_argument('slug', nargs='*', help='Yalnızca bu hikâyeler. Boşsa hepsi.')

    def handle(self, *args, **options):
        secilen = options['slug'] or list(HIKAYE_BY_SLUG)
        if bilinmeyen := set(secilen) - set(HIKAYE_BY_SLUG):
            raise CommandError(f'Böyle bir hikâye yok: {", ".join(sorted(bilinmeyen))}')
        anahtar = _anahtar()
        kartlar = dict(KARTLAR)
        hatali = []
        with ThreadPoolExecutor(max_workers=4) as havuz:
            isler = {
                slug: havuz.submit(ozetle, HIKAYE_BY_SLUG[slug]['metin'], anahtar)
                for slug in secilen
            }
        for slug, is_ in isler.items():
            try:
                kartlar[slug] = is_.result()
                self.stdout.write(f'{slug}: üretildi')
            except Exception as hata:
                hatali.append(slug)
                self.stderr.write(f'{slug}: üretilemedi, eski kart duruyor. {type(hata).__name__}: {hata}'[:300].replace(anahtar, '***'))
        KART_DOSYASI.write_text(
            json.dumps(kartlar, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n'
        )
        if hatali:
            raise CommandError(f'Tekrar deneyin: {" ".join(hatali)}')
        self.stdout.write(f'Model: {MODEL}. Kartları hikâyelerle karşılaştırıp kontrol edin.')
