# Brommer onderhoud

Bijhouden van tankbeurten, onderhoud en reparaties van mijn brommer (Mash Scrambler 2025, 50cc, 139FMB-motor).

- **Invoeren:** de webapp op de telefoon (installeerbaar op het beginscherm). De gegevens worden lokaal opgeslagen en naar `data.json` in deze repository gestuurd.
- **Inzage in de browser:** `overzicht.html` (via GitHub Pages) toont km-stand, verbruik met grafiek, mijlpalen, tankbeurten en onderhoud.
- **Excel:** een GitHub Action maakt `brommer-overzicht.xlsx` opnieuw elke keer dat `data.json` verandert, en zet het in deze repository.

Deze repository is publiek. Iedereen kan de gegevens lezen, maar niemand kan ze wijzigen: schrijven vereist een token met rechten op deze repository, en dat staat alleen op mijn telefoon.

## Eenmalige installatie

1. Maak op GitHub een publieke repository aan, bijvoorbeeld `brommer-onderhoud`, en push deze map ernaartoe.
2. **Settings → Pages**: bron `main`, map `/ (root)`. De app staat daarna op `https://<gebruiker>.github.io/brommer-onderhoud/`, het overzicht op `.../overzicht.html`.
3. **Settings → Actions → General → Workflow permissions**: kies "Read and write permissions", zodat de Action het Excel-bestand kan committen.
4. Maak een token: GitHub → Settings → Developer settings → Fine-grained tokens → Generate new token.
   - Resource owner: jezelf. Repository access: alleen deze repository.
   - Permissions: **Contents → Read and write**. Verder niets.
   - Geen vervaldatum nodig.
5. Open de app op je telefoon → tabblad **Gegevens** → vul repository (`gebruiker/brommer-onderhoud`) en token in → **Koppelen**. Daarna gaan alle nieuwe invoeren direct naar GitHub.

## Let op

- Wie de repository kan lezen, ziet ook km-stand, tankbeurten en kosten.
- Het token staat alleen in de app op je telefoon. Zet het nooit in een bestand of in een commit.
- Op een nieuw apparaat laadt de app de gegevens automatisch uit GitHub, zodra je de koppeling hebt ingevuld.
