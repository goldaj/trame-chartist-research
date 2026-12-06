# Cycle 41 · DECAY : quelle mémoire pour lire les mêmes rangs ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/32efccb90e86925b5a6a2ddf8906f1d66069007a/research/s3r_exotic/PROTOCOL_41_DECAY.md). Cinq plis annuels 2017–21, 43 800 origines BTC/USD Bitstamp H1 ; embargo de 20 h. Un seul entraînement par année, gelé pendant le pli de score. Le token et le seuil restent fixes : pondérer l'ancienneté ne modifie que les pentes. Le contrôle inversé utilise exactement les mêmes poids en sens contraire et le contrôle tronqué garde le même effectif pondéré approximatif.

| Année | Ancre | Uniforme | 180 j | 365 j | 720 j | Poids inversés | Troncature appariée |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,69 % | 53,73 % | 53,69 % | 53,73 % | 53,90 % | 53,68 % |
| 2018 | 56,66 % | 57,17 % | 56,96 % | 57,33 % | 57,14 % | 56,93 % | 57,01 % |
| 2019 | 55,60 % | 57,36 % | 57,20 % | 57,14 % | 57,22 % | 57,34 % | 57,17 % |
| 2020 | 56,00 % | 56,69 % | 56,42 % | 56,22 % | 56,58 % | 56,56 % | 56,28 % |
| 2021 | 53,63 % | 53,53 % | 53,60 % | 53,33 % | 53,41 % | 53,39 % | 53,14 % |
| Regroupé | 55,01 % | 55,63 % | 55,53 % | 55,49 % | 55,56 % | 55,58 % | 55,40 % |

**Résultat négatif.** La pondération exponentielle primaire fait −0,14 pp contre l’uniforme (IC95 apparié [−0,32 ; +0,04] pp ; deux années sur cinq au-dessus) et −0,09 pp contre le renversement du vecteur de poids (une seule année au-dessus). Les demi-vies alternatives ne dépassent pas la pondération uniforme. On n'observe pas ici de gain à privilégier globalement les configurations récentes. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : poids positifs normalisés et taille effective conservée par inversion, Ridge uniforme égal en tolérance, intervention sur exemples et labels futurs sans effet sur la fit, bras ancre et GATE linéaire identiques, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.decay --out exotic41`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** revenir au contenu du token avec une représentation de la dominance entre sous-trajectoires, qui compare des portions de courbe non chevauchantes au lieu de pondérer les années.
