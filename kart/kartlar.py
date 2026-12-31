"""Demo hikâyelerinin özet kartları.

Kartlar `manage.py kartlari_uret` ile bir kez üretilir, hikâyelerle karşılaştırılıp
kontrol edilir ve kartlar.json dosyasında durur. Baş ağrısı kartı elle yazılmıştır. Boş alan ekranda "Belirtilmedi" görünür.
"""

import json
from pathlib import Path

KART_DOSYASI = Path(__file__).resolve().parent / 'kartlar.json'

ALANLAR = [
    ('sikayet', 'Şikâyet'),
    ('baslangic', 'Başlangıç'),
    ('siklik_sure', 'Sıklık ve süre'),
    ('artiran', 'Artıran'),
    ('azaltan', 'Azaltan'),
    ('eslik_edenler', 'Eşlik edenler'),
    ('denenen_ilac', 'Denenen ilaç'),
    ('aile_oykusu', 'Aile öyküsü'),
    ('hastalik_alerji', 'Bilinen hastalık ve alerji'),
]

KARTLAR = json.loads(KART_DOSYASI.read_text(encoding='utf-8'))
