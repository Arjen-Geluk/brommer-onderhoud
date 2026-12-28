# Brommer onderhoud — conventies

Topic-repo in de rubriek Brommer-reizen van de portfoliosite van Arjen Geluk. De algemene conventies
(structuur, licentie, publiceren) staan in `CLAUDE.md` van `Arjen-Geluk/arjen-geluk.github.io`.
Gebruik en installatie staan in `README.md`.

## Structuur

- `index.html` — de app om in te voeren (telefoon, installeerbaar), alles inline.
- `overzicht.html` — alleen lezen, leest `data.json`.
- `sw.js`, `manifest.webmanifest`, `icons/` — voor de installeerbare app. Komt er een bestand bij dat
  offline nodig is, zet het dan in `BESTANDEN` en verhoog `CACHE` in `sw.js`.
- `scripts/bouw_overzicht.py` — maakt `brommer-overzicht.xlsx` uit `data.json`.

## Gegevens

- `data.json` wordt door de app op de telefoon geschreven, rechtstreeks op `main`. Wijzig het niet met
  de hand: de app overschrijft het met de eigen gegevens zolang daar iets niet verstuurd is.
- `brommer-overzicht.xlsx` wordt door de GitHub Action gemaakt bij elke wijziging van `data.json`. Niet
  met de hand wijzigen.
- `main` krijgt dus ook commits van de app en de Action: haal eerst de laatste versie op en forceer
  nooit een push.
- Verandert de opbouw van `data.json`, pas dan `index.html`, `overzicht.html` en het script samen aan.
- De repo is publiek. Het GitHub-token staat alleen in de app op de telefoon, nooit in een bestand of commit.

## Publiceren

- GitHub Pages: "Deploy from a branch", branch `main`, map `/ (root)`.

## Huisstijl (design system)

Alle pagina's volgen het design system **Navigation**,
https://claude.ai/artifact/6F27EjgQKsX2xBuRW7kX1i. Waarden staan inline in de pagina.

- Kopbalk met navy achtergrond, anker en naam in hoofdletters; daaronder panelen en kaarten.
- Elke pagina heeft een terugknop `<a class="terug">`: `overzicht.html` naar `./` ("← Invoer"),
  `index.html` naar `https://arjen-geluk.github.io/` ("← Arjen Geluk").
- Nederlandstalige teksten.

## Licentie

CC BY-NC-ND 4.0 (zie `LICENSE`). Geen losse licentiekeuzes zonder overleg.
