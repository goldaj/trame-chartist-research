# D1-347 · DUALDICT : phrases nouvelles, alphabet prix-volume

Le dictionnaire de dix lettres distingue le même mouvement si le volume est supérieur ou non à sa médiane de calibration. Le dictionnaire prix seul ferme **8,92 phrases** en moyenne, le produit prix-volume **9,98**, et son témoin au volume permuté **9,99**. Sur les 1 706 jours ajustables, 831 conservent une phrase ouverte avec le vrai signal, contre 975 pour le prix seul. La différence de longueur n’est pas un gain en bits ni un score de prévision du prochain token.

| Bras (1 826 jours) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Inventaires seuls | 54,682 % | 0,247803 |
| Dictionnaire prix seul | 53,554 % | 0,247986 |
| Dictionnaire prix/volume permuté | 54,589 % | 0,247820 |
| Dictionnaire prix/volume réel | 54,393 % | 0,247979 |

Le vrai dictionnaire fait **−0,127 point** contre TWIN (IC [−1,218 ; +0,965] point) et **−0,195 point** contre le volume permuté. Son gain brut face aux phrases prix seul (+0,839 point) ne passe pas le contrôle apparié, et l’inventaire simple est nominalement meilleur que le vrai dictionnaire sans gain indépendant établi. Le changement de frontières est réel ; l’intérêt prédictif ne l’est pas.

[Code](../../../research/token_grammar/dualdict_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures de collision prix/volume, reconstruction, absence de réécriture à ancre fixe et invariance au futur ; deux exécutions identiques octet pour octet. Réserve fermée.