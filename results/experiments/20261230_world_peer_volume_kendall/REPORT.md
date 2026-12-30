# WORLD J1 — Le volume relatif des pairs ne transporte pas la concordance

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · gel c8ee0534d51308cda7e488e8be420429087a0464.

**88 scores, 24/24 témoins parent reproduits exactement, 64 nouveaux dont contrôles.** Quatre séries natives Bitstamp 2018–21, 16 SHA-256 vérifiés, TRAIN 148 dates, 2019 et 2020–21 appariés par actif. 6 561 mots synthétiques, rangs et invariance affine croissante, inversion simultanée et réflexion ; 188 préfixes ; deux exécutions CPU monothread 4,583/4,707 s, fichiers identiques SHA-256 `6e302e7811e64f199cd8f9879a6ce800ea22696651d4eebd55ea2d3caad34a87`.

## BA (%)

| Bras | BTC 2019 | BTC 2020–21 | ETH 2019 | ETH 2020–21 | XRP 2019 | XRP 2020–21 | LTC 2019 | LTC 2020–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | 56,510 | 55,271 | 58,100 | 56,684 | 53,709 | 53,245 |
| COUNT | 51,651 | 57,365 | 52,652 | 57,356 | 56,267 | 55,998 | 54,557 | 51,372 |
| RES-Q | 51,005 | 57,362 | 53,818 | 52,546 | 50,558 | 49,312 | 53,498 | 52,735 |
| VOL-OWN | 50,938 | 55,465 | 50,419 | 54,009 | 58,100 | 56,684 | 51,201 | 51,529 |
| VOL-PEER | 51,005 | 57,362 | 50,818 | 52,618 | 50,792 | 52,854 | 49,842 | 49,311 |
| VOL-RES | 52,950 | 51,855 | 55,265 | 47,921 | 58,017 | 54,089 | 51,209 | 51,123 |
| VOL-ABS-PEER | 51,005 | 57,362 | 51,709 | 51,818 | 54,940 | 53,417 | 52,357 | 51,076 |
| VOL-ROT | 51,985 | 56,599 | 56,510 | 55,271 | 58,100 | 56,684 | 50,083 | 52,867 |
| VOL-LAG7 | 54,781 | 53,341 | 54,461 | 52,247 | 55,287 | 54,456 | 48,461 | 51,686 |
| VOL-MARKET | 51,005 | 57,362 | 49,632 | 50,671 | 58,100 | 56,684 | 47,988 | 47,868 |
| VOL-DELTA | 50,786 | 52,159 | 52,198 | 48,007 | 56,546 | 53,999 | 53,709 | 53,245 |

**BTC récent.** 371/731 codes VOL-OWN et VOL-PEER différents. VOL-OWN 55,465 % contre LAST 57,362 %, 20 réparations toutes classe0, 39 dégradations toutes classe1, borne −3,122 pp vs LAST. VOL-PEER, VOL-ABS-PEER et VOL-MARKET exactement LAST malgré codes différents et appuis distincts. VOL-PEER à même fenêtre bat certes VOL-OWN (borne +0,606 pp), mais c'est le retour à LAST. VOL-RES 51,855 % (97R/134D, borne −8,855) ; VOL-DELTA 52,159 % (44R classe1 contre 94D classe0, b−7,646). VOL-ROT 56,599 %, supérieur numériquement à VOL-OWN mais sous LAST et COUNT, VOL-LAG7 53,341 %. Tous les plafonds TRAIN-soutenus BTC récents = LAST. Le signal 2019 de VOL-LAG7, 54,781 %, ne possède pas de borne positive vs LAST et retombe sous référence.

**Transport.** 16/64 bras exactement LAST ; 0 borne positive vs LAST, 1 vs COUNT (ETH ROT 2019, alias LAST). Aucun ≥60 %, aucun plafond TRAIN-soutenu ≥60 %. Maximum soutenu XRP VOL-ABS-PEER 2019, 59,110 %, prévision réelle 54,940 %. Le rang local élimine les unités mais ne rend pas les volumes contemporains de marchés différents causalement équivalents ; la médiane de rangs n'est ni un flux signé ni la liquidité globale. Les horloges D1 sont communes et l'appariement ne prouve pas une disponibilité historique au-delà de la convention clôture. Les champs hérités des agrégats sont explicités au protocole ; vsLag correspond au bras VOL-ROT, non VOL-LAG7.

Aucun retune. Pas de comparaison appariée à CUT/TWIN absents, aucune réserve ouverte, aucune recommandation d'investissement. Hypothèse rejetée pour promotion, poursuivre une autre famille.
