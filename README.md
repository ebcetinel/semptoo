<p align="center"><img src="logo/semptoo-simge.svg" width="96" alt="Semptoo logo"></p>

<h1 align="center">Semptoo</h1>

<p align="center">
  Turns what a patient went through, told in their own words, into one clear card to show the doctor.<br>
  <a href="https://semptoo.vercel.app"><strong>Try the live demo</strong></a> (in Turkish)
</p>

| Home | Follow-up questions | Summary card | Doctor view |
|---|---|---|---|
| <img src="docs/home.jpg" width="200" alt="Home page with an example summary card"> | <img src="docs/chat.jpg" width="200" alt="Semptoo asks whether the headache comes with blurred vision"> | <img src="docs/card.jpg" width="200" alt="Summary card with the answers added"> | <img src="docs/doctor.jpg" width="200" alt="Large-type view to show the doctor"> |

## Why

People can wait weeks for a doctor's appointment, then forget half of what they meant to say in the few minutes they get. Semptoo helps them prepare while they wait and arrive with everything on a single card.

## What the demo does

1. Pick one of four fictional patient stories and read it in the patient's own words.
2. Answer three short follow-up questions by choosing from ready-made replies. Each answer is added to the card.
3. Review the card and correct any line.
4. Show it to the doctor in a large, plain view, or save it as a one-page PDF.

## Principles

- **No diagnosis.** Semptoo never names a possible illness or suggests a treatment.
- **Nothing invented.** The card only holds what the patient said. Anything missing reads "Belirtilmedi" (not stated).
- **Private by design.** The demo collects no health information. Answers and edits stay in the browser tab and are never sent to the server.

All stories are fictional. This is a demo, not a medical device. If you have a health problem, see a doctor.

## How it works

- **Python 3.15 and Django 6.1**, with Django templates, plain CSS and plain JavaScript. There is no front-end framework, build step or database.
- **Gemini** was used once, ahead of time, to turn stories into structured cards. The output was checked against each story, two lines were shortened, and one of the four cards was written without it. The live site makes no AI calls.
- **The follow-up questions** and their answers are fixed text, not generated while you use the site.
- **PDF export** uses the browser's print dialog with a print stylesheet.
- **Vercel** hosts the site.

| Path | What is there |
|---|---|
| `kart/hikayeler.py` | The four fictional stories |
| `kart/sorular.py` | Follow-up questions and ready-made answers |
| `kart/kartlar.json` | The prepared summary cards |
| `kart/ozet.py` | Prompt, schema and checks for card generation |
| `kart/static/kart/js/` | Chat, card editing and doctor view |

## Run it locally

You need Python 3.15.

```
git clone https://github.com/ebcetinel/semptoo.git
cd semptoo
python -m venv .venv
.venv\Scripts\activate        # macOS and Linux: source .venv/bin/activate
pip install Django==6.1.4
python manage.py runserver
```

Then open http://127.0.0.1:8000. Run the tests with `python manage.py test`.

## What's next

A version for real patients, with free text and voice input, will only open after medical and legal review.

## Türkçe

Semptoo, hastanın kendi sözleriyle anlattıklarını doktora gösterilebilecek tek bir özet karta dönüştürür. Teşhis koymaz, tedavi önermez. Şu anki sürüm bir demodur, hikâyelerin hepsi uydurmadır: https://semptoo.vercel.app

## Fonts

[Onest](kart/static/kart/yazi/onest-OFL.txt) and [Caveat](kart/static/kart/yazi/caveat-OFL.txt) are used under the SIL Open Font License.
