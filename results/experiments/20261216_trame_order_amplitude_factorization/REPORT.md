# TRAME — Séparer l'ordre des extrêmes et l'amplitude

**Test synthétique, pas une prévision BTC.** Hypothèse : une grammaire à deux champs conserve deux informations indépendantes et permet de les combiner ; son champ d'amplitude peut casser sous changement d'échelle même si le champ ordinal reste stable.

Protocole avant calcul : 4 096 lignes TRAIN, 8 192 lignes MONITOR, graine 1712161849 ; extrêmes ordonnés et amplitude de la clôture plantés indépendamment. Quatre mécanismes pour la réponse suivante : ordre seul, amplitude seule, XOR des deux, tirage indépendant. Bruit d'étiquette de 20 % sauf témoin nul. Chaque modèle est une table de fréquences sur TRAIN ; le seuil est la médiane TRAIN du déplacement final absolu en log. Aucun nouveau seuil ou poids appris sur MONITOR. Témoin de changement d'échelle : déplacement final multiplié par 1,9 dans MONITOR seulement, sans modification de l'ordre des extrêmes. Contrôle positif de recalibration : même conversion explicitement appliquée à des copies non labellisées de TRAIN pour recalculer la médiane de référence (le facteur générateur est supposé connu pour ce contrôle).

Balanced accuracy, sans abstention :

| Mécanisme planté | Fréquence simple | Ordre | Amplitude | Deux champs | Deux champs, échelle ×1,9 non compensée | Deux champs, conversion connue |
|---|---:|---:|---:|---:|---:|---:|
| Ordre | 50,00 % | 80,19 % | 50,33 % | 80,19 % | 80,19 % | 80,19 % |
| Amplitude | 50,00 % | 50,00 % | 78,69 % | 78,69 % | 55,35 % | 78,69 % |
| Interaction XOR | 50,00 % | 49,96 % | 50,00 % | 78,69 % | 55,38 % | 78,69 % |
| Nul | 50,00 % | 49,98 % | 50,00 % | 49,53 % | 50,14 % | 49,53 % |

Le résultat montre pourquoi juxtaposer deux mesures ne suffit pas : il faut une règle capable d'exprimer leur interaction, et un seuil dont le sens survit à la conversion. Il ne prouve ni interaction BTC ni robustesse au changement de régime inconnu. La conversion connue est un témoin positif, pas une méthode de détection. Prochaine expérience distincte : calibrer avec des **échelles causales disponibles avant chaque token**, comparer au seuil figé et à une échelle passée de même fréquence, puis appliquer le protocole à des données pré-2022 seulement si un avantage synthétique plus réaliste persiste. Reproduction : `node audit.js`. Aucun prix, modèle de trading, GPU ni réserve utilisé.
