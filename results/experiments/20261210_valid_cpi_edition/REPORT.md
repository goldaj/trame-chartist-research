# VALID · Vingt-trois éditions IPC à cheval sur deux mois ou plus
Dans D1-855, **23 des 25 éditions** traversent une frontière de mois UTC, et **les 24 mois** contiennent plus d’une édition selon l’horloge du signal. Une édition contribue de **16 à 35 jours**. Le bootstrap calendaire risque donc de séparer les observations portant exactement le même champ macro. Le regrouper par édition ne change pas la conclusion sur ces 725 mêmes jours.

| Contraste, en points de précision équilibrée | Écart | IC 95 %, 1 mois | IC 95 %, 1 édition | IC 95 %, 3 éditions contiguës |
|---|---:|---:|---:|---:|
| Leader courant − TWIN | −1,014 | [−2,741 ; +0,601] | [−2,458 ; +0,317] | [−2,342 ; +0,294] |
| Leader courant − titre seul | +0,378 | [−0,125 ; +0,931] | [−0,128 ; +0,923] | [−0,136 ; +0,888] |

Les intervalles restent descriptifs, et plus étroit ne veut pas dire plus robuste. Les 25 éditions ne sont pas garanties indépendantes. Pour les prochains pilotes macro, compter les éditions et préspécifier un regroupement respectant leur disponibilité, en complément des blocs calendaires. Aucune nouvelle sélection, aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_cpi_edition.py) · [Agrégats](metrics.json). Deux lectures identiques. Le script reçoit l’archive privée originale D1-855 puis le dossier des quatre rééditions qualifiées par WORLD.
