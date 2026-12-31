"""Demodaki hazır hikâyeler. Hepsi uydurmadır, gerçek bir kişiye dayanmaz."""

HIKAYELER = [
    {
        'slug': 'bas-agrisi',
        'baslik': 'Geçmeyen baş ağrısı',
        'alinti': 'karanlık odada uzanınca biraz geçiyor',
        'metin': (
            'Yaklaşık üç haftadır başım ağrıyor. Genelde sağ tarafta, zonklar gibi. '
            'Haftada üç dört kere oluyor, öğleden sonra başlıyor, akşama kadar sürüyor. '
            'Işık rahatsız ediyor, bazen midem bulanıyor. Bilgisayar başında uzun kalınca '
            'artıyor, karanlık odada uzanınca biraz geçiyor. İki kere parasetamol aldım, '
            'pek işe yaramadı. Annemde de migren var. Bir de uykum bozuldu.'
        ),
    },
    {
        'slug': 'mide-yanmasi',
        'baslik': 'Yemekten sonra mide yanması',
        'alinti': 'biraz iyi geldi ama geçmedi',
        'metin': (
            'Midem yanıyor, iki aydır falan. En çok akşam yemeğinden sonra oluyor, yatınca '
            'daha kötü. Ağzıma acı su geliyor. Haftada beş gün var diyebilirim, bir iki saat '
            'sürüyor. Kahveyi azalttım, biraz iyi geldi ama geçmedi. Eczaneden çiğneme '
            'tableti aldım, o an rahatlatıyor. Kilo vermedim, kusmam da yok. Babamda da mide '
            'rahatsızlığı vardı. Penisiline alerjim var, onu da söyleyeyim.'
        ),
    },
    {
        'slug': 'diz-agrisi',
        'baslik': 'Merdiven inerken diz ağrısı',
        'alinti': 'on dakika yürüyünce açılıyor',
        'metin': (
            'Sağ dizim merdiven inerken ağrıyor. Çıkarken o kadar değil, inerken çok. Beş ay '
            'önce başladı galiba, taşınmıştık o ara, çok eşya kaldırdım. Sabahları tutuk '
            'oluyor, on dakika yürüyünce açılıyor. Uzun oturunca da kalkarken zorlanıyorum. '
            'Şişlik görmedim, düşmedim de. Buz koyunca rahatlıyor. Bir hafta ağrı kesici jel '
            'sürdüm, pek fark etmedi. Tansiyonum var, onun için ilaç kullanıyorum.'
        ),
    },
    {
        'slug': 'oksuruk',
        'baslik': 'Bir türlü bitmeyen öksürük',
        'alinti': 'nezle geçti, öksürük kaldı',
        'metin': (
            'Bir aydır öksürüyorum, bir türlü bitmedi. Önce nezle olmuştum, nezle geçti, '
            'öksürük kaldı. Kuru, balgam yok. Gece yatınca artıyor, bazen uykudan uyandırıyor. '
            'Soğuk havaya çıkınca da hemen başlıyor. Ateşim olmadı. Ilık ballı limon içince '
            'yarım saat kadar kesiliyor. Bir şişe öksürük şurubu bitirdim, işe yaramadı. '
            'Sigara içmiyorum. Evde kedimiz var, ondan mı bilmiyorum.'
        ),
    },
]

HIKAYE_BY_SLUG = {hikaye['slug']: hikaye for hikaye in HIKAYELER}
