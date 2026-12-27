# Cohérence du prior de lissage sous quotient mondial

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/5bd31769726adac98dfadf32bfe9560efc0bfbc9/research/glass_ceiling/20261227_world_quotient_prior_consistency/PROTOCOL.md). Aucun marché, données synthétiques exclusivement. 5460 états ordonnés énumérés, 418 identités de projection, 69620 comparaisons exactes de choix de classe (244 discordances). Tests PASS.

## Identité

Pour n pairs, q=(n00,n01,n10,n11), m(q)=n!/(∏q_i!), M=4^n, K=C(n+3,3). Soit A>0 la masse totale du pseudo-comptage pour une classe future et x_j le compte de l'état ordonné j. Le posterior prédictif agrégé d'un prior symétrique ordonné est Σ_{j→q}(x_j+A/M)/(N+A) = (x_q+A m(q)/M)/(N+A). Le prior plat sur le quotient donne (x_q+A/K)/(N+A), généralement autre distribution. Égalité si m(q)=M/K, ou n=1 (pas de compression). La projection commute avec l'addition de pseudo-comptages **si et seulement si** on additionne aussi les masses correspondantes ; ce n'est pas une preuve d'exchangeabilité réelle.

| n | états ordonnés | classes anonymes | multiplicité min–max |
|---:|---:|---:|---:|
| 1 | 4 | 4 | 1–1 |
| 2 | 16 | 10 | 1–2 |
| 3 | 64 | 20 | 1–6 |
| 4 | 256 | 35 | 1–24 |
| 5 | 1024 | 56 | 1–60 |
| 6 | 4096 | 84 | 1–180 |

## Effet sur le prochain signe

Avec masse commune A, score de classe y : (x_y+α)/(N_y+A). Produit croisé : Δ=x1(N0+A)−x0(N1+A)+α(N0−N1). Si N0=N1, le pseudo-comptage commun s'annule : la décision ne dépend pas de α. Sinon, le choix du prior peut franchir zéro (égalité classée non-hausse). Exemple du test n=3, A=20, q=(0,0,0,3), m=1, N0=8,N1=16,x0=3,x1=4. Projeté α=5/16 : 3,3125/28 < 4,3125/36, hausse ; plat α=1 : 4/28 > 5/36, non-hausse. Même observation agrégée, même masse totale, signe différent.

| N0 | N1 | Comparaisons | Désaccords |
|---:|---:|---:|---:|
| 8 | 8 | 1620 | 0 |
| 8 | 16 | 3060 | 24 |
| 8 | 32 | 5940 | 60 |
| 16 | 8 | 3060 | 12 |
| 16 | 16 | 5780 | 0 |
| 16 | 32 | 11220 | 56 |
| 32 | 8 | 5940 | 48 |
| 32 | 16 | 11220 | 44 |
| 32 | 32 | 21780 | 0 |

244 désaccords sur 69 620 comparaisons exhaustives dans le domaine choisi, zéro lorsque classes à taille égale. Ce pourcentage n'est pas une fréquence de marché. Intervertir les classes inverse exactement le score signé, y compris les égalités qui restent nulles ; la convention binaire d'égalité explique une partie de l'asymétrie des comptes de décisions.

## Implication

Un modèle mondial qui regroupe les actifs par largeur/rotation ne doit pas confondre réduction des paramètres et modification du prior. À masse totale égale, le prior projeté contrôle la première, le prior plat teste une hypothèse alternative d'égalité entre classes agrégées. Aucun des deux ne garantit une meilleure direction ; la structure de dépendance peut rendre la symétrie ordonnée ou anonyme inappropriée. En future expérience, comparer à priori les deux, mêmes données et même masse totale ; ne pas choisir après TEST. Aucun score marché ou promu, aucun accès supplémentaire. 
