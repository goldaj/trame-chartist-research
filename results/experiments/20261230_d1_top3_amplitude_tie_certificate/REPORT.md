# J+1 · panier de trois amplitudes : somme, persistance et certificat d'égalité

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json) · [Fixture historique](../20261214_gram_activity_tie_run/REPORT.md).

**Conclusion négative.** La certification d'un signe de panier est utile sur mots synthétiques riches en égalités, mais **aucune ambiguïté de somme ou de persistance sur les six fenêtres de marché examinées**. Les trois modalités de somme donnent exactement les mêmes directions (6/6), idem persistance (6/6). Ce ne sont pas trois confirmations indépendantes. 12/12 BA parent, 48 nouveaux scores, 60 avec rejeux. 12/48 bornes positives LAST, 4/48 COUNT8, une seule positive simultanément : le témoin retardé en 2019, pas la chronologie cible et pas transporté en 2020–21. 0/48 ≥60 %.

## BA sur les mêmes cibles (%)
| Fenêtre | n | LAST | COUNT8 | SUM-FIRST | SUM-LAST | SUM-CERT | RUN-FIRST | RUN-LAST | RUN-CERT | JOINT | LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 48,078 | 48,078 | 48,078 | 46,185 | 46,185 | 46,185 | 49,028 | 50,708 |
| 2016 | 366 | 46,932 | 54,954 | 49,212 | 49,212 | 49,212 | 51,474 | 51,474 | 51,474 | 49,212 | 48,306 |
| 2017 | 365 | 53,403 | 49,180 | 54,327 | 54,327 | 54,327 | 54,015 | 54,015 | 54,015 | 54,327 | 54,235 |
| 2018 | 365 | 55,632 | 51,347 | 51,906 | 51,906 | 51,906 | 52,143 | 52,143 | 52,143 | 51,849 | 50,008 |
| 2019 | 365 | 48,995 | 50,239 | 49,510 | 49,510 | 49,510 | 53,992 | 53,992 | 53,992 | 52,200 | 56,108 |
| 2020–21 | 731 | 57,362 | 52,992 | 48,337 | 48,337 | 48,337 | 54,923 | 54,923 | 54,923 | 50,655 | 53,777 |

- 6 561 mots synthétiques : somme ambiguë 4 074, persistance 5 418 ; malgré accord des premiers/derniers, 1 586 et 1 832 restent ambigus. En revanche, **0/2 557 jours** de test avec signe de somme ou de persistance ambigu. Le certificat change donc la sécurité de représentation théorique, pas une décision sur ces données. Ceci n'établit pas l'absence de toute égalité d'amplitude : seulement l'absence d'ambiguïté de signe dans la fenêtre et le budget retenus.
- 2020–21 SUM-CERT 48,337 % vs LAST 57,362 %, 188R245D (cl0 61R137D, cl1 127R108D), borne −13,362 points. RUN-CERT 54,923 % ; borne +3,211 points contre SUM-FIRST mais −5,668 LAST et −1,209 COUNT8, 82R94D (cl0 25R63D, cl1 57R31D). Les deux bénéficient de 731/731 labels en support dual, plafonds libres et duals égaux LAST.
- JOINT (675 codes distincts de SUM-FIRST, alphabet plus grand) 50,655 %, 118R171D, borne −10,301 LAST, plafond égal LAST. Pas de capacité directionnelle gagnée en fusionnant les deux certificats. 
- LAG7 2019 56,108 %, borne +1,194 LAST et +1,958 COUNT8. Récent 53,777 %, borne −6,462 LAST, −2,231 COUNT8 ; le témoin ne se transfère pas. Les maxima libres et duals du lot = 58,969 % LAG7 en 2015 (réel 50,708 %, sous COUNT8 55,274 %). Aucun oracle statique du lot ne passe 60 %.
- Séparer l'incertitude d'un token de l'incertitude du prochain signe. Ne pas chercher à créer artificiellement davantage d'égalités en modifiant la quantification ou le nombre de plus grands retours sur ces mêmes données.

## Reproductibilité
6 561 mots ternaires et certificats vérifiés indépendamment par les 56 sous-ensembles possibles, invariances de renversement/complément/échelle, 116 préfixes recalculés, 12/12 BA parent, deux reprises V8 5.741 et 5.677 s, agrégats identiques FNV-1a 64 `9a8732e362e2fde1`.

`node run.js /chemin/vers/csv-BTC-tronque-lignes-1-3654.csv`

Uniquement le [CSV historique épinglé](https://github.com/goldaj/trame-chartist-research/blob/17f987a290a2470940c07cc83e5f6fa05072f56a/research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv), lignes 1–3654. Aucun prix, vecteur individuel, accès réserve ou transaction. Aucun modèle promu.
