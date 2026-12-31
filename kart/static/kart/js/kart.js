// Kart sayfasının dört ekranı: sohbet, bekle, kart, doktor.
// Düzeltmeler yalnızca bu sayfada, bellekte durur. Hiçbir yere gönderilmez, saklanmaz.
const kok = document.documentElement;
const sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;
kok.dataset.ekran = 'sohbet';

document.addEventListener('DOMContentLoaded', () => {
  const sec = (secici) => document.querySelector(secici);
  const hepsi = (secici) => [...document.querySelectorAll(secici)];
  const duzenle = sec('[data-duzenle]');
  const not = sec('[data-not]');

  function goster(ekran, odakla = true) {
    kok.dataset.ekran = ekran;
    window.scrollTo(0, 0);
    if (odakla) sec(`.ekran-${ekran} h1`).focus({ preventScroll: true });
  }

  function duzenlemeyiAyarla(acik) {
    kok.classList.toggle('duzende', acik);
    duzenle.textContent = acik ? 'Düzenlemeyi bitir' : 'Düzenle';
    duzenle.setAttribute('aria-pressed', acik);
    not.textContent = acik ? 'Düzeltmeleriniz yalnızca bu sayfada kalır, hiçbir yere gönderilmez.' : '';
  }

  function yansit(kutu) {
    const deger = kutu.value.trim() || 'Belirtilmedi';
    hepsi(`[data-goster="${kutu.dataset.alan}"]`).forEach((yer) => { yer.textContent = deger; });
  }
  hepsi('[data-alan]').forEach((kutu) => kutu.addEventListener('input', () => yansit(kutu)));

  // Sohbetteki yanıtı satırın sonuna ekler, satır boşsa büyük harfle başlatır.
  function karta(alan, metin) {
    const kutu = sec(`[data-alan="${alan}"]`);
    kutu.value = kutu.value.trim()
      ? `${kutu.value.trim()}, ${metin}`
      : metin[0].toLocaleUpperCase('tr') + metin.slice(1);
    yansit(kutu);
    sec(`[data-satir="${alan}"]`).classList.add('yanitli');
  }

  duzenle.addEventListener('click', () => duzenlemeyiAyarla(!kok.classList.contains('duzende')));
  sec('[data-pdf]').addEventListener('click', () => window.print());

  // Telefonun geri tuşu da doktor ekranını kapatsın.
  sec('[data-doktor]').addEventListener('click', () => {
    duzenlemeyiAyarla(false);
    history.pushState({ ekran: 'doktor' }, '');
    goster('doktor');
  });
  sec('[data-kapat]').addEventListener('click', () => history.back());
  window.addEventListener('popstate', (olay) => {
    goster(olay.state?.ekran === 'doktor' ? 'doktor' : 'kart');
  });

  // Sayfa doktor ekranındayken yenilenirse karttan başlanır.
  if (history.state) history.replaceState(null, '');
  sec('[data-dugmeler]').hidden = false;
  sohbetiBaslat({
    sakin,
    karta,
    bitince: () => {
      goster('bekle', false);
      setTimeout(() => goster('kart'), sakin ? 0 : 1800);
    },
  });
});
