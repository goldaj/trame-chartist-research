# VALID · Retirer l’alternance change surtout la force, pas la décision

À coefficient gelé, l’ablation ne change pas le numérateur d’aire et ne retourne aucun signe résolu. Elle change en revanche **7 131 / 8 760** probabilités à H+1 et **293 / 365** à J+1 (tolérance 10⁻¹²). Malgré cela, seules **30** directions H+1 et **4** J+1 changent.

- **H+1 :** 14 erreurs réparées, 16 créées par rapport à la boucle originale. 53,728 % → **53,704 %**, sous CUT 53,807 %.
- **J+1 :** 2 réparations, 2 erreurs créées. 55,698 % → **55,711 %** ; le petit déplacement équilibré malgré zéro net tient au poids différent des classes, **pas** à quatre corrections nettes.

Les coefficients restent +0,01 H1 et −0,01 J1 ; pas de nouveau fit ni sélection. La différence vient de l’échelle L1 et ne démontre ni nouvelle phase ni pouvoir directionnel. Précontrôle UTC à J+1, mêmes fenêtres Bitstamp et mêmes repères, réserve intacte. `OPENBLAS_NUM_THREADS=1 python run.py 3600 TRAME_DATA` et version 86400 · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).