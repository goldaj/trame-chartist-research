# H+1 — Un rythme de huit signes ne bat pas le compteur global

Le test traduit la [fixture des motifs circulaires](../20261215_gram_rhythm_orbit_phase/REPORT.md) sur BTC horaire. Il pose une question étroite : les rotations d’un même motif partagent-elles assez d’information pour mieux prévoir l’amplitude du prochain token, en gardant la phase exacte et la direction de CUT ? Les quatre bras apprennent après clôture, sur les mêmes cas.

| Période | Observations | Compteur global | Motif seul | Chronologique | Motif + phase |
|---|---:|---:|---:|---:|---:|
| 2018–19 | 17 520 | **39,01 %** | 37,75 % | 36,10 % | 35,97 % |
| 2020–21 | 17 512 | **33,63 %** | 32,45 % | 30,58 % | 30,60 % |

Les taux sont des tokens exacts. La log-loss de motif + phase est plus mauvaise que le chronologique en 2018–19 (écart 0,00178, IC [0,00094 ; 0,00271]) et ne s’en distingue pas en 2020–21. Le motif sans phase a une log-loss presque équivalente au compteur global, sans gain robuste établi. Le top-1 du motif + phase ne gagne face au chronologique dans aucune des deux périodes de manière établie, et reste sous le compteur global. Huit cas récents sortent des quatre bras faute de contexte consécutif admissible ; aucun remplissage.

**Décision :** ne pas promouvoir cette syntaxe binaire sur le BTC H+1. La fixture établit ce qu’on perd quand un rythme réellement répétitif est désancré ; elle ne prouve pas qu’un tel rythme est exploitable ici. Les décisions de sens restent CUT (57,27 % et 55,31 % de précision équilibrée sur ces deux lots). Aucun score sur réserve, pas de test d’ordre ou de rendement.

[Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Depuis la racine du panel : `python check.py BASE.py`, source parent épinglée dans le script.
