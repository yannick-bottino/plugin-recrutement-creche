#!/usr/bin/env python3
"""Aide REST Airtable, de repli quand aucun connecteur Airtable n'est disponible.

Usage :
    from airtable_rest import api, list_all_records, BASE, TABLE

Configuration (variables d'environnement) :
    AIRTABLE_API_KEY (ou AIRTABLE_TOKEN) : Personal Access Token, scopes
        data.records:read/write + schema.bases:read sur la base.
    AIRTABLE_BASE_ID : base du recrutement (défaut : valeur configurée).
    AIRTABLE_TABLE_FAMILLES : table du pipeline familles (défaut : valeur configurée).

Pièges :
- PATCH remplace TOUT le champ : pour ajouter à Notes famille ou Prochaine action,
  lire la fiche d'abord, concaténer ancienne valeur et nouvelle entrée datée, puis PATCH.
- L'endpoint meta (schéma) peut répondre 404 si le token n'a pas schema.bases:read :
  déduire les choix des champs à choix depuis les fiches existantes.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("AIRTABLE_BASE_ID", "")  # valeur de airtable.base_id (table Paramètres)
TABLE = os.environ.get("AIRTABLE_TABLE_FAMILLES", "Familles")


def _verifier_base():
    if not BASE:
        raise SystemExit("AIRTABLE_BASE_ID manquant : mettre la valeur de airtable.base_id (table Paramètres).")


def get_token():
    tok = os.environ.get("AIRTABLE_API_KEY") or os.environ.get("AIRTABLE_TOKEN")
    if not tok:
        raise SystemExit("Définir la variable d'environnement AIRTABLE_API_KEY.")
    return tok


def api(path, method="GET", body=None, base=BASE):
    _verifier_base()
    url = f"https://api.airtable.com/v0/{base}/{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + get_token())
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode())


def list_all_records(table=TABLE, page_size=100):
    """Parcourt toutes les pages d'une table (gestion de l'offset)."""
    records, offset = [], None
    while True:
        path = f"{table}?pageSize={page_size}"
        if offset:
            path += "&offset=" + urllib.parse.quote(offset)
        st, data = api(path)
        if st != 200:
            raise RuntimeError(f"GET {path} -> {st} {data}")
        records.extend(data.get("records", []))
        offset = data.get("offset")
        if not offset:
            return records


if __name__ == "__main__":
    recs = list_all_records()
    print(f"{len(recs)} fiches, ex : {[r['fields'].get('Enfant') for r in recs[:5]]}")
