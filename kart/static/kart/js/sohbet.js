// Ek sorular. Yanıtlar hazırdır, yalnızca bu sayfada durur, hiçbir yere gönderilmez.
// karta(alan, metin) yanıtı karta ekler, bitince() kart ekranını açar.
function sohbetiBaslat({ sakin, karta, bitince }) {
  const sec = (secici) => document.querySelector(secici);
  const sorular = JSON.parse(sec('#sorular').textContent);
  const akis = sec('[data-akis]');
  const secenekler = sec('[data-secenekler]');
  const adimlar = [...document.querySelectorAll('[data-adim]')];
  const bekle = (ms) => new Promise((bitti) => setTimeout(bitti, sakin ? 0 : ms));
  let kapandi = false;

  function oge(etiket, sinif, metin) {
    const yeni = document.createElement(etiket);
    yeni.className = sinif;
    if (metin) yeni.textContent = metin;
    return yeni;
  }

  function ekle(yeni) {
    akis.append(yeni);
    sec('[data-son]').scrollIntoView({ block: 'end', behavior: sakin ? 'auto' : 'smooth' });
    return yeni;
  }

  async function semptooDesin(metin) {
    const yaziyor = oge('div', 'balon balon-semptoo yaziyor');
    yaziyor.setAttribute('aria-hidden', 'true');
    yaziyor.append(oge('i', ''), oge('i', ''), oge('i', ''));
    ekle(yaziyor);
    await bekle(800);
    yaziyor.remove();
    ekle(oge('p', 'balon balon-semptoo', metin));
  }

  function dugmeler(liste) {
    secenekler.replaceChildren(...liste.map(({ metin, sinif, tikla }) => {
      const dugme = oge('button', sinif, metin);
      dugme.type = 'button';
      dugme.addEventListener('click', tikla);
      return dugme;
    }));
    sec('[data-son]').scrollIntoView({ block: 'end', behavior: sakin ? 'auto' : 'smooth' });
  }

  function yanitSec(soru) {
    return new Promise((secildi) => {
      dugmeler(soru.yanitlar.map(([metin, kartMetni]) => ({
        metin,
        sinif: 'yanit',
        tikla: () => secildi({ metin, kartMetni }),
      })));
      secenekler.setAttribute('aria-label', soru.soru);
    });
  }

  function bitir() {
    if (kapandi) return;
    kapandi = true;
    bitince();
  }

  async function yuru() {
    await semptooDesin('Anlattıklarınızı okudum. Doktorunuzun merak edebileceği birkaç şey daha sorayım.');
    for (const [sira, soru] of sorular.entries()) {
      adimlar[sira].dataset.adim = 'simdi';
      await bekle(350);
      await semptooDesin(soru.soru);
      const { metin, kartMetni } = await yanitSec(soru);
      if (kapandi) return;
      secenekler.replaceChildren();
      secenekler.focus({ preventScroll: true });
      ekle(oge('p', 'balon balon-hasta', metin));
      karta(soru.alan, kartMetni);
      adimlar[sira].dataset.adim = 'bitti';
      await bekle(350);
      const fis = oge('p', 'fis');
      fis.append(oge('span', 'etiket', `Karta eklendi: ${soru.etiket}`), oge('strong', '', kartMetni));
      ekle(fis);
    }
    await bekle(350);
    await semptooDesin('Teşekkürler, yanıtlarınızı karta ekledim. Yanlış olan varsa kartta düzeltebilirsiniz.');
    sec('[data-gec]').hidden = true;
    dugmeler([{ metin: 'Kartı göster', sinif: 'dugme', tikla: () => bitir() }]);
  }

  sec('[data-gec]').addEventListener('click', bitir);
  yuru();
}
