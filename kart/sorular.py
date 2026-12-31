"""Demodaki ek sorular ve hazır yanıtları. Yapay zekâ üretmez, hepsi elle yazılmıştır.

Ziyaretçi metin yazmaz, hikâyedeki kişi yerine hazır yanıtlardan birini seçer. Yanıtlar
tarayıcıdan çıkmaz. Sorular hastalık adı söylemez, teşhis ya da tedavi ima etmez.
Her yanıt: (düğmede görünen söz, karta eklenen metin).
"""

SORULAR = {
    'bas-agrisi': [
        {
            'soru': 'Ağrı sırasında görmenizde bulanıklık oluyor mu?',
            'alan': 'eslik_edenler',
            'yanitlar': [
                ('Evet, ara sıra', 'ara sıra bulanık görme'),
                ('Hayır, olmuyor', 'bulanık görme yok'),
                ('Emin değilim', 'bulanık görme konusunda emin değil'),
            ],
        },
        {
            'soru': 'Gürültü ya da kokular ağrınızı artırıyor mu?',
            'alan': 'artiran',
            'yanitlar': [
                ('Gürültü artırıyor', 'gürültü'),
                ('İkisi de artırıyor', 'gürültü, kokular'),
                ('Hayır, artırmıyor', 'gürültü ve kokuyla artış yok'),
            ],
        },
        {
            'soru': 'Bilinen bir hastalığınız ya da alerjiniz var mı?',
            'alan': 'hastalik_alerji',
            'yanitlar': [
                ('Bildiğim bir şey yok', 'bilinen hastalık ya da alerji yok'),
                ('Polen alerjim var', 'polen alerjisi'),
                ('Tansiyonum var', 'tansiyon'),
            ],
        },
    ],
    'mide-yanmasi': [
        {
            'soru': 'Yutarken takılma hissi oluyor mu?',
            'alan': 'eslik_edenler',
            'yanitlar': [
                ('Evet, ara sıra', 'ara sıra yutarken takılma hissi'),
                ('Hayır, olmuyor', 'yutarken takılma yok'),
                ('Emin değilim', 'yutarken takılma konusunda emin değil'),
            ],
        },
        {
            'soru': 'Acılı ya da yağlı yiyince yanma artıyor mu?',
            'alan': 'artiran',
            'yanitlar': [
                ('Acılı yiyince artıyor', 'acılı yemek'),
                ('İkisinde de artıyor', 'acılı ve yağlı yemek'),
                ('Fark görmedim', 'acılı ya da yağlı yemekte fark yok'),
            ],
        },
        {
            'soru': 'Yanma sizi gece uykudan uyandırıyor mu?',
            'alan': 'siklik_sure',
            'yanitlar': [
                ('Evet, bazen', 'bazen gece uykudan uyandırıyor'),
                ('Hayır, uyandırmıyor', 'gece uykudan uyandırmıyor'),
                ('Emin değilim', 'gece uyandırdığından emin değil'),
            ],
        },
    ],
    'diz-agrisi': [
        {
            'soru': 'Ağrı ne sıklıkta oluyor?',
            'alan': 'siklik_sure',
            'yanitlar': [
                ('Her gün', 'her gün'),
                ('Haftada birkaç gün', 'haftada birkaç gün'),
                ('Ara sıra, düzensiz', 'ara sıra, düzensiz'),
            ],
        },
        {
            'soru': 'Dizinizde kilitlenme ya da boşalma hissi oluyor mu?',
            'alan': 'eslik_edenler',
            'yanitlar': [
                ('Bazen kilitleniyor', 'bazen kilitlenme'),
                ('Bazen boşalıyor', 'bazen boşalma hissi'),
                ('Hayır, ikisi de yok', 'kilitlenme ve boşalma hissi yok'),
            ],
        },
        {
            'soru': 'Ailenizde diz ya da eklem sorunu olan var mı?',
            'alan': 'aile_oykusu',
            'yanitlar': [
                ('Annemde var', 'annede diz ya da eklem sorunu'),
                ('Hayır, yok', 'diz ya da eklem sorunu yok'),
                ('Bilmiyorum', 'diz ya da eklem sorunu bilinmiyor'),
            ],
        },
    ],
    'oksuruk': [
        {
            'soru': 'Nefes alıp verirken hırıltı duyuyor musunuz?',
            'alan': 'eslik_edenler',
            'yanitlar': [
                ('Evet, geceleri', 'geceleri hırıltı'),
                ('Hayır, duymuyorum', 'hırıltı yok'),
                ('Emin değilim', 'hırıltı konusunda emin değil'),
            ],
        },
        {
            'soru': 'Kedinizin yanındayken öksürüğünüz artıyor mu?',
            'alan': 'artiran',
            'yanitlar': [
                ('Evet, artıyor', 'kedinin yanında'),
                ('Hayır, artmıyor', 'kedinin yanında artış yok'),
                ('Dikkat etmedim', 'kedinin yanında artışa dikkat etmemiş'),
            ],
        },
        {
            'soru': 'Ailenizde alerjisi olan var mı?',
            'alan': 'aile_oykusu',
            'yanitlar': [
                ('Kardeşimde var', 'kardeşte alerji'),
                ('Hayır, yok', 'alerji yok'),
                ('Bilmiyorum', 'alerji bilinmiyor'),
            ],
        },
    ],
}
