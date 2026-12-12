# H1 — L’avantage sur les grands mouvements stables survit aux deux marques médianes

43 800 origines de référence ; **43 798** rapprochées dans ce test. Les deux sorties et le groupe « grand et stable » (**21 594 h**, d’après la définition originale d’amplitude et de marque d’origine) sont gelés. Toutes les contributions utilisent les dénominateurs des classes canoniques.

| Origine → arrivée | Label qui change, support complet | Différentiel sur support complet | Label qui change, grand/stable | Contribution grand/stable (IC mensuel 95 %) |
|---|---:|---:|---:|---:|
| Exacte → exacte | 0 | +1,375 pp | 0 | +1,009 [+0,660 ; +1,352] |
| Médiane → exacte | 2 273 | −1,621 pp | 0 | +1,009 [+0,660 ; +1,352] |
| Exacte → médiane | 1 999 | +1,392 pp | 44 | +1,010 [+0,654 ; +1,361] |
| Médiane → médiane | 3 376 | −1,628 pp | 105 | **+0,905 [+0,560 ; +1,256]** |

Double contrôle : la marque **d’origine** inverse le différentiel agrégé sur ce test, la marque d’arrivée seule ne l’inverse pas. Dans le groupe grand/stable déjà défini, lisser les deux extrémités réduit la contribution d’environ un dixième, pas à zéro. C’est une caractérisation plus solide du contraste historique, pas la validation d’un signal de marché à l’origine. Aucun groupe ou label alternatif n’entre dans les prévisions. Le groupe exact restant résistant à l’ancre par définition ne constitue pas un nouveau test ; l’information ici est sa résistance à la marque d’arrivée.

Reproduire : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022 avec les mêmes imports que le [croisement VALID](../20261212_valid_h1_anchor_amplitude_cross/REPORT.md). [Protocole](PROTOCOL.md). Aucun modèle réentraîné, aucune réserve.
