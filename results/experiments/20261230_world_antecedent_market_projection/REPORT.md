# Projection du marché de pairs ajustée en amont · WORLD J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json) · [Témoins du lot précédent](../20261230_world_oriented_market_area/REPORT.md).

**Conclusion négative.** Rendre le coefficient de neutralisation adaptatif et estimer l'intercept n'apporte aucune amélioration causale robuste. Les 24/24 BA des témoins précédents sont identiques, 64 nouvelles évaluations, 88 scores/rejeux. 18/64 alias exacts de LAST, 0/64 borne positive face à LAST, 1/64 face à COUNT, 0/64 simultanément, 0/64 BA ≥60 %. Les poids et l'intercept sont estimés sur les 24 jours antérieurs, jamais sur les 8 jours à encoder ou sur la réponse à prévoir.

| Actif | Période | n | LAST | COUNT | RES-Q | BETA-Q | AFF-Q | BETA-L | AFF-L | BETA-CAT | JOINT | ROT | LAG7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51,005 | 51,651 | 51,005 | 51,322 | 47,615 | 49,926 | 49,324 | 51,005 | 50,009 | 51,005 | 52,502 |
| BTC | 2020–21 | 731 | 57,362 | 57,365 | 57,362 | 52,444 | 52,088 | 55,100 | 54,886 | 57,362 | 53,243 | 57,362 | 53,593 |
| ETH | 2019 | 365 | 56,510 | 52,652 | 53,818 | 55,097 | 54,138 | 56,224 | 53,307 | 56,510 | 56,929 | 53,611 | 46,027 |
| ETH | 2020–21 | 731 | 55,271 | 57,356 | 52,546 | 54,225 | 52,081 | 53,436 | 53,516 | 55,271 | 53,603 | 53,903 | 51,514 |
| XRP | 2019 | 365 | 58,100 | 56,267 | 50,558 | 48,620 | 50,754 | 51,078 | 52,262 | 58,100 | 48,620 | 58,100 | 58,100 |
| XRP | 2020–21 | 731 | 56,684 | 55,998 | 49,312 | 46,140 | 52,934 | 49,002 | 55,130 | 56,684 | 47,596 | 56,684 | 56,684 |
| LTC | 2019 | 365 | 53,709 | 54,557 | 53,498 | 53,709 | 49,309 | 52,155 | 51,149 | 53,709 | 53,709 | 51,014 | 50,706 |
| LTC | 2020–21 | 731 | 53,245 | 51,372 | 52,735 | 53,245 | 51,531 | 52,511 | 51,148 | 53,245 | 53,245 | 52,612 | 51,010 |

## Mécanisme

- BTC 2020–21 : BETA-Q remplace 246/731 codes de RES-Q, support complet, mais 52,444 % contre 57,362 % pour RES-Q/LAST. 143R/172D, classe 0 44R/96D et classe 1 99R/76D, borne −8,670 points face au témoin. AFF-Q 52,088 %, borne −9,604, support complet. Le résidu mieux ajusté sur une fenêtre précédente n'est pas nécessairement mieux orienté vers le label futur.
- BETA-CAT, description du coefficient estimé, change 489 codes par rapport à RES-Q, 657/731 en support, **aucune décision distincte de LAST**. JOINT change 700 codes (alphabet plus grand), même support, 53,243 %, 126R/150D, borne −7,757 LAST ; plafond libre 58,110 % mais soutenu 57,362 %. Toutes les variantes récentes BTC ont un plafond soutenu égal à LAST malgré des supports différents. 
- Les deux contrôles sont eux-mêmes insuffisants : ROT reproduit LAST pour BTC ; LAG7 tombe à 53,593 %. Pour ETH 2019, JOINT 56,929 % contre LAST 56,510 % mais borne −3,088 ; l'unique borne positive contre COUNT vient de BETA-CAT (+0,528 point), alias exact de LAST, pas de JOINT. En 2020–21 JOINT 53,603 % sous LAST 55,271 %. 
- XRP 2019 : maximum libre et soutenu 58,635 % pour ROT, témoin de destruction, et résultat exact LAST 58,100 %. Le terme sans intercept tombe à 48,620 % et l'ajustement affine 50,754 %. Aucun appui pour ajuster un autre seuil sur ces mêmes dates.

## Reproductibilité

16 SHA, calendrier commun et TRAIN 148 dates. 6 561 configurations ternaires (deux points pour ajustement et deux pour application), orthogonalité sur le bloc d'ajustement, reconstruction exacte, invariance de facteur positif et dégénérescence ; 188 préfixes recalculés. Deux exécutions mono-CPU, 3,667 s et 3,438 s, fichiers identiques (cmp, SHA-256 `20e0b0f61fdf2b7d79bd6eb0051f76905abc36858921a595135420e458fe486d`). Python 3.12.16, NumPy 2.3.5. 

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21
```

Arguments : répertoires qualifiés des fichiers annuels Bitstamp USD, empreintes vérifiées. Aucune nouvelle archive, ni prix, poids ou résultat individuel publié. DEV uniquement, pas de TWIN/CUT appariés par origine, réserve 2022–26 fermée. Pas d'ordre ni conclusion financière. Ne pas retuner la longueur de projection sur ces fenêtres.
