// "Girişi tekrar oynat": bölüm yeniden eklenince CSS animasyonları baştan başlar.
const dugme = document.querySelector('.tekrar');
dugme.hidden = false;
dugme.addEventListener('click', () => {
  const giris = document.querySelector('.giris');
  giris.replaceWith(giris.cloneNode(true));
  window.scrollTo(0, 0);
});
