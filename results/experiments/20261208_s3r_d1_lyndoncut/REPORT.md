# D1-587 LYNDONCUT : l'ordre de l'alphabet change la découpe et le score

Découper le mot complet des seize signes horaires en facteurs de Lyndon décroissants, sans émettre de frontières dans un fragment ouvert. C'est l'usage chartiste du [découpage lexical de Duval](https://www.sciencedirect.com/science/article/pii/0196677483900172). Deux témoins vérifient si l'ordre ordinal choisi ou ses frontières apportent réellement le signal.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Ordre −1, 0, +1 | 53,792 % | 0,247541 |
| Ordre 0, −1, +1 | 54,597 % | 0,247296 |
| Longueurs du candidat tournées | 53,233 % | 0,247648 |
| Marges seules | 54,148 % | 0,247579 |
| TWIN intact | 54,521 % | 0,247736 |

En moyenne 3,71 facteurs sur 1 706 origines ajustables (1 826 au total). Changer l'alphabet change la coupe dans 1 495 cas (87,6 %) ; tourner les longueurs dans 1 595 (93,5 %) et change 86 décisions. Le bras préspécifié est à −0,729 point de TWIN, IC 95 % [−2,060 ; +0,619]. Le +0,077 point brut du témoin d'alphabet n'est pas une confirmation : ce n'est pas le bras principal et il est seulement exploratoire. La différence de +0,559 point contre la rotation des longueurs n'exclut pas zéro [−0,493 ; +1,656]. Aucun gain établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/lyndoncut_d1.py). Rejeu : `python research/token_grammar/lyndoncut_d1.py daily587/a` avec dépendances projet et BLAS mono-thread. Les 510 mots binaires de longueur 1 à 8 passent les invariants ; test de futur modifié et deux replays exacts. IC mensuels appariés par 2 000 rééchantillonnages. G1/G2/CX96 non rejoués, TWIN comparable. Aucun accès aux réserves ni marchés.
