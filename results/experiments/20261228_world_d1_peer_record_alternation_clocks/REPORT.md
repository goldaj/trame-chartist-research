# Vote des horloges de records alternés — monde J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/662b208d96eeb0c9559f592056b7f344fc764fa7/results/experiments/20261228_world_d1_peer_record_alternation_clocks/PROTOCOL.md). 96 évaluations, 32 805 fixtures de modes, 262 440 contrôles et 784 durées décalées exactes sur quatre actifs. 16 SHA, dates identiques, TRAIN 330/695 et DEV 365/731 ; parité BA de COUNT sur 8/8 fenêtres-cibles avec le lot intercalé gap/corps. Fraction exacte par actif. Pas de nouvelle acquisition ni de réserve.

| Cible (2020–21) | LAST | COUNT | TWO | ONE | UNIT | FIX | LENGTH | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57.362 % | 59.011 % | 51.384 % | 52.736 % | 55.934 % | 56.927 % | 58.664 % | 50.299 % |
| ETH | 55.271 % | 55.506 % | 55.423 % | 55.411 % | 54.290 % | 54.110 % | 55.961 % | 55.285 % |
| XRP | 56.684 % | 57.029 % | 53.244 % | 56.234 % | 56.397 % | 53.961 % | 56.958 % | 52.539 % |
| LTC | 53.245 % | 51.533 % | 53.134 % | 50.880 % | 51.512 % | 52.054 % | 51.975 % | 48.395 % |

BTC : 296 clôtures des trois pairs pour TWO contre 389 ONE, 274 UNIT et 546 FIX ; les votes TWO diffèrent de ONE sur 393/731, UNIT 385, FIX499, décalage durée323, token retardé131, dernier côté139. TWO-VOTE 51,384 % contre COUNT 59,011 %, 91 réparations/148 dommages, −57 bonnes décisions, borne −11,253 points. Fixe56,927 ; UNIT55,934 ; CLOCK-LAG51,050 ; longueur seule58,664 (−1 bonne décision, borne −1,701). Le vote conjoint signe/côté 50,299 % ne bat pas non plus le signe seul. ETH FRESH56,196 vs COUNT55,506 gain ponctuel non qualifié ; LTC TWO53,134 vs COUNT51,533 mais sous LAST53,245. Pas de transport ni attribution à la double alternance, et le constat algébrique du côté redondant lors d'un déclenchement ne constitue pas un signal. [Agrégats](metrics.json), aucune promotion.
