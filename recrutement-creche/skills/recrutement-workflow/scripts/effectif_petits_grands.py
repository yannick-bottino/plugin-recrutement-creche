#!/usr/bin/env python3
"""Effectif present de la creche : petits vs grands (derniere annee).

Usage : AIRTABLE_API_KEY=... python3 effectif_petits_grands.py [AAAA-AAAA] [JJ/MM/AAAA]
Variables : AIRTABLE_API_KEY (ou AIRTABLE_TOKEN), AIRTABLE_BASE_ID, AIRTABLE_TABLE_FAMILLES.

Grand = ne en (annee scolaire de debut - 2), soit par exemple pour AAAA-AAAA les nes en AAAA - 2.
Voir references/effectif-petits-grands.md pour la methode et les pieges.
"""
import datetime, json, os, sys, urllib.parse, urllib.request
from collections import Counter

BASE = os.environ.get('AIRTABLE_BASE_ID', '')  # valeur de airtable.base_id (table Paramètres)
TABLE = os.environ.get('AIRTABLE_TABLE_FAMILLES', 'Familles')
CAPACITE = os.environ.get('CRECHE_CAPACITE', '?')  # valeur de creche.capacite
TOKEN = os.environ.get('AIRTABLE_API_KEY') or os.environ.get('AIRTABLE_TOKEN')
if not TOKEN:
    sys.exit("Definir la variable d'environnement AIRTABLE_API_KEY.")

_auj = datetime.date.today()
_debut = _auj.year if _auj.month >= 9 else _auj.year - 1
annee = sys.argv[1] if len(sys.argv) > 1 else f'{_debut}-{_debut + 1}'
if len(sys.argv) > 2:
    j, m, a = sys.argv[2].split('/')
    aujourdhui = datetime.date(int(a), int(m), int(j))
else:
    aujourdhui = datetime.date.today()

formule = "OR({Etat}='Int\u00e9gr\u00e9',{Etat}='En adaptation')"
url = (f'https://api.airtable.com/v0/{BASE}/{TABLE}?maxRecords=200&filterByFormula='
       + urllib.parse.quote(formule))
req = urllib.request.Request(url, headers={'Authorization': f'Bearer {TOKEN}'})
records = json.load(urllib.request.urlopen(req))['records']

pres, ignores = [], []
for r in records:
    f = r['fields']
    if annee not in (f.get('Ann\u00e9e cible') or []):
        ignores.append((f.get('Enfant'), 'annee cible hors perimetre (parti ?)'))
        continue
    dn = f.get('Date de naissance')
    if not dn:
        ignores.append((f.get('Enfant'), 'sans date de naissance (doublon probable)'))
        continue
    pres.append({'nom': f.get('Enfant'), 'naissance': datetime.date.fromisoformat(dn),
                 'etat': f.get('Etat'), 'cat': f.get('Cat\u00e9gorie')})

debut = int(annee.split('-')[0])
annee_grands = debut - 2
grands = [p for p in pres if p['naissance'].year == annee_grands]
petits = [p for p in pres if p['naissance'].year >= annee_grands + 1]

assert len(grands) + len(petits) == len(pres), 'enfant hors des deux categories'

def show(titre, lot):
    print(f"\n{titre} = {len(lot)}")
    for p in sorted(lot, key=lambda x: x['naissance']):
        mois = int((aujourdhui - p['naissance']).days / 30.44)
        print(f"  {p['nom']:12} ne le {p['naissance']} ({mois} mois) [{p['etat']}] cat={p['cat']}")

print(f"Annee {annee} | au {aujourdhui} | presents {len(pres)}")
show(f"DERNIERE ANNEE (nes en {annee_grands})", grands)
show(f"PAS EN DERNIERE ANNEE (nes en {annee_grands + 1} et apres)", petits)
print('\nIgnores:', dict(Counter(i[1] for i in ignores)) or 'aucun')
print(f"Rappel: {CAPACITE} places agréées. Partent en septembre {debut + 1} : {len(grands)}")
