"""Maakt brommer-overzicht.xlsx uit data.json.

Gebruik: python scripts/bouw_overzicht.py data.json brommer-overzicht.xlsx
"""
import json
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

SRC = sys.argv[1] if len(sys.argv) > 1 else "data.json"
DST = sys.argv[2] if len(sys.argv) > 2 else "brommer-overzicht.xlsx"
MIJLPALEN = [580, 700, 1000, 1750, 2500]

with open(SRC, encoding="utf-8") as f:
    data = json.load(f)

KOP_FONT = Font(bold=True, color="FFFFFF")
KOP_FILL = PatternFill("solid", fgColor="1F3A5F")


def kop(ws, koppen):
    ws.append(koppen)
    for cel in ws[1]:
        cel.font = KOP_FONT
        cel.fill = KOP_FILL
        cel.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"


def breedtes(ws, breedten):
    for i, breedte in enumerate(breedten, start=1):
        ws.column_dimensions[get_column_letter(i)].width = breedte


wb = Workbook()

# Tanken: formules, zodat het literprijs en het verbruik in Excel zelf worden berekend
ws = wb.active
ws.title = "Tanken"
kop(ws, ["Datum", "Km-stand", "Liter", "Tankkosten €", "€ per liter", "Km sinds vorige", "L/100 km", "Brandstof"])
tanken = sorted(data.get("tanken", []), key=lambda t: t["km"])
for i, t in enumerate(tanken):
    r = i + 2
    # Nieuwe invoer heeft 'kosten'; oudere invoer heeft liter x prijs
    kosten = t["kosten"] if "kosten" in t else t.get("liter", 0) * t.get("prijs", 0)
    ws.append([
        t["datum"],
        t["km"],
        t["liter"],
        kosten,
        f'=IF(C{r}>0,D{r}/C{r},"")',
        f"=B{r}-B{r-1}" if i > 0 else None,
        f'=IF(F{r}>0,C{r}/F{r}*100,"")' if i > 0 else None,
        t.get("brandstof", ""),
    ])
laatste = max(len(tanken) + 1, 2)
ws["I1"] = "Samenvatting"
ws["I1"].font = Font(bold=True)
ws["I2"] = "Totaal km gereden"
ws["J2"] = f"=SUM(F2:F{laatste})"
ws["I3"] = "Totaal liter"
ws["J3"] = f"=SUM(C2:C{laatste})"
ws["I4"] = "Totaal tankkosten €"
ws["J4"] = f"=SUM(D2:D{laatste})"
ws["I5"] = "Gemiddeld L/100 km"
ws["J5"] = f'=IF(J2>0,SUMIF(F2:F{laatste},">0",C2:C{laatste})/J2*100,"")'
for rij in range(2, laatste + 1):
    ws[f"D{rij}"].number_format = "€ #,##0.00"
    ws[f"E{rij}"].number_format = "€ #,##0.000"
    ws[f"G{rij}"].number_format = "0.0"
ws["J4"].number_format = "€ #,##0.00"
ws["J5"].number_format = "0.0"
breedtes(ws, [12, 12, 10, 14, 12, 16, 12, 12, 24, 14])

# Onderhoud
ws = wb.create_sheet("Onderhoud")
kop(ws, ["Datum", "Km-stand", "Soort", "Omschrijving", "Kosten €"])
for o in sorted(data.get("onderhoud", []), key=lambda o: o["datum"]):
    ws.append([o["datum"], o.get("km", 0), o.get("soort", ""), o.get("omschrijving", ""), o.get("kosten", 0)])
    ws[f"E{ws.max_row}"].number_format = "€ #,##0.00"
breedtes(ws, [12, 12, 20, 50, 12])

# Gegevens (huidige km-stand; de mijlpalen verwijzen hiernaar)
gegevens = wb.create_sheet("Gegevens")
kop(gegevens, ["Eigenschap", "Waarde"])
gegevens.append(["Huidige km-stand", data.get("km", 0)])
breedtes(gegevens, [24, 14])

# Mijlpalen
ws = wb.create_sheet("Mijlpalen")
kop(ws, ["Bij km", "Gedaan", "Status"])
for m in MIJLPALEN:
    r = ws.max_row + 1
    ws.append([m, "Ja" if m in data.get("gedaan", []) else "Nee",
               f'=IF(B{r}="Ja","Gedaan",IF(Gegevens!B2>=A{r},"Nu doen","Nog "&(A{r}-Gegevens!B2)&" km"))'])
breedtes(ws, [12, 12, 24])

wb.save(DST)
print("Geschreven:", DST)
