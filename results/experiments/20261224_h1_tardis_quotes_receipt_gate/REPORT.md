# Cotations Bitstamp reçues avant l'origine : divergence sur 14 des 24 heures

**24 décembre 2026 — contrôle de source, pas de prévision.** [Protocole antérieur au téléchargement](../../../research/market_data/20261224_bitstamp_tardis_quotes_receipt_gate.md).

## Résultat

| Mesure (1er juillet 2019 UTC) | Résultat |
|---|---:|
| Cotations BTCUSD | 41 239 |
| Identité, date locale ou ordre de réception incorrects | 0 |
| Cotations invalides (prix/tailles non positifs, non finis, bid > ask) | 0 |
| Réceptions avant horodatage exchange | 0 |
| Égalité des deux horloges | 0 |
| Clôtures avec dernière cotation admissible reçue depuis ≤60 s | 24/24 |
| Clôtures admissibles selon l'horloge exchange | 24/24 |
| Message choisi différent sur le même lot | 14/24 (58,33 %) |
| Message choisi selon exchange non reçu avant l'origine | 14/24 (58,33 %) |
| Sensibilité descriptive sur 23 heures intérieures (sans minuit de fin, ajouté après calcul pour le risque de censure du fichier) | 14/23 (60,87 %) |

Le témoin par horloge exchange anticipe donc parfois l'état reçu chez le collecteur. Le contrôle porte sur l'identité des messages; il ne démontre ni modification de la direction d'une prévision, ni amélioration du score. Les cotations Tardis sont reconstituées à partir des mises à jour L2 de Bitstamp plutôt qu'un canal natif best bid/ask. La date de réception Tardis ne prouve pas la disponibilité chez un autre observateur. Pas de donnée au-delà de 2021, pas de modèle, pas de réserve ouverte. CUT 55,308 % et TWIN 56,317 % inchangés.

## Provenance et reproductibilité

- [Fichier borné](https://datasets.tardis.dev/v1/bitstamp/quotes/2019/07/01/BTCUSD.csv.gz), 879 126 octets et SHA256 `962171727b9d2cc5548aa063f12b792c0583b50cd1aa0f80d6dcc930b2abdd6f`.
- Premier GET sans suivi : 302 (0 octet, 3,327 s); suivi HTTPS normal de cette redirection, avec plafond restant 36 s et 20 Mio : HTTP 200 (5,930 s). Un seul fichier utile, aucun autre jour. Pas de clé ni compte.
- [Schéma des cotations](https://docs.tardis.dev/downloadable-csv-files/data-types#quotes), [guide Bitstamp](https://docs.tardis.dev/historical-data-details/bitstamp). L'exemple indexé 2019 a été remplacé dans la page actuelle par un exemple 2026, qui n'a pas été consulté; la règle du premier jour UTC reste documentée. Ne pas redistribuer les cotations brutes.
- Python 3, bibliothèque standard, une exécution <1 s pour deux relectures identiques. Exécuter `OMP_NUM_THREADS=1 timeout 60 python check.py quotes.csv.gz`. Aucun prix, taille ou résultat par origine publié.
- Fenêtre stricte `[origine−60s, origine)` ; le dernier état invalide n'est pas remplacé par un état antérieur. En cas d'égalité, ordre des lignes. Le témoin exchange peut choisir une cotation reçue ultérieurement (objet du test). À minuit final, une réception dans le fichier suivant manque potentiellement : sensibilité 23 origines intérieures.

### Code intégral `check.py`

```python
import csv, gzip, hashlib, json, math, sys
from pathlib import Path
from datetime import datetime, timezone

file=Path(sys.argv[1])
start=int(datetime(2019,7,1,tzinfo=timezone.utc).timestamp())*10**6
hour=3600*10**6
age=60*10**6
origins=[start+k*hour for k in range(1,25)]
required={'exchange','symbol','timestamp','local_timestamp','ask_amount','ask_price','bid_price','bid_amount'}
counts={'rows':0,'invalid':0,'wrong_identity':0,'outside_day':0,'local_inversions':0,'exchange_inversions':0,'equal_clock_rows':0,'local_before_exchange':0}
local=[None]*24; exchange=[None]*24; late=[False]*24
last_local=last_exchange=None
def update(buf, idx, clock, row, valid, arrival):
    old=buf[idx]
    val=(clock,row,valid,arrival)
    if old is None or val[:2]>old[:2]:buf[idx]=val

with gzip.open(file,'rt',encoding='utf-8',newline='') as f:
    rows=csv.DictReader(f)
    if set(rows.fieldnames or [])!=required: raise ValueError('schema mismatch')
    for i,r in enumerate(rows):
        counts['rows']+=1
        e=int(r['timestamp']); l=int(r['local_timestamp'])
        if r['exchange']!='bitstamp' or r['symbol']!='BTCUSD':
            counts['wrong_identity']+=1; continue
        if not start<=l<start+24*hour:counts['outside_day']+=1
        if last_local is not None and l<last_local: counts['local_inversions']+=1
        if last_exchange is not None and e<last_exchange: counts['exchange_inversions']+=1
        last_local=l;last_exchange=e
        counts['equal_clock_rows']+=int(l==e)
        counts['local_before_exchange']+=int(l<e)
        try:
            a,b,qa,qb=(float(r[k]) for k in ('ask_price','bid_price','ask_amount','bid_amount'))
            valid=all(math.isfinite(x) and x>0 for x in (a,b,qa,qb)) and b<=a
        except ValueError:valid=False
        counts['invalid']+=int(not valid)
        # Match only clocks within the final 60 seconds of each fixed hourly origin.
        for clock,buf in ((l,local),(e,exchange)):
            k=(clock-start)//hour
            if 0<=k<24 and origins[k]-age<=clock<origins[k]:
                update(buf,k,clock,i,valid,l)
                if buf is exchange and valid and l>=origins[k]:late[k]=True
if counts['wrong_identity'] or counts['outside_day'] or counts['local_inversions']:
    raise ValueError('identity, local date or capture-order mismatch: '+json.dumps(counts))
# Invalid final state is not silently forward-filled.
def admitted(x):return x is not None and x[2]
counts.update({'origins':24,'local_valid_recent':sum(map(admitted,local)),
'exchange_valid_recent':sum(map(admitted,exchange)),
'common_admissible':sum(admitted(a) and admitted(b) for a,b in zip(local,exchange)),
'different_selected_on_common':sum(admitted(a) and admitted(b) and a[1]!=b[1] for a,b in zip(local,exchange)),
'selected_exchange_not_received_before_origin':sum(admitted(b) and b[3]>=o for b,o in zip(exchange,origins)),
'any_recent_valid_exchange_event_received_late':sum(late),
'interior_origins':23,
'interior_different_selected':sum(admitted(a) and admitted(b) and a[1]!=b[1] for a,b in zip(local[:-1],exchange[:-1])),
'interior_selected_exchange_late':sum(admitted(b) and b[3]>=o for b,o in zip(exchange[:-1],origins[:-1])),
'local_missing_recent':sum(x is None for x in local),
'local_invalid_final_state':sum(x is not None and not x[2] for x in local),
'bytes':file.stat().st_size,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
print(json.dumps(counts,sort_keys=True,indent=2))

```

## Suite conditionnelle

Le lot source passe la porte. Pour tester une information non redondante, préenregistrer une cohorte de premiers jours séparés (TRAIN/DEV), contrôle d'incidents, même cible et masque CUT, restriction à la réception, comparer prix/volume seuls à prix/volume + spread et déséquilibre. Les premiers jours ne constituent pas une cohorte intacte représentative. Aucun gain directionnel annoncé ici.
