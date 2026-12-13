# D1 · Lire le chemin certifié hors retournement ne résout pas le plafond

1 826 jours, traités même quand aucun retournement certifié ne se ferme. Fréquences de la table des signes et état terminal identiques pour le chemin réel et le témoin permuté par paires.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Fréquences et état terminal | 52,647 % | 0,248382 | 54 / 89 |
| + ordre réel du certificat au fil de la journée | **52,325 %** | 0,248306 | 54 / 95 |
| Même modèle complet, champs temporels masqués | 52,630 % | 0,248545 | 59 / 94 |
| + ordre permuté, même composition | 52,198 % | 0,248506 | 64 / 107 |

Réel −2,195 points contre TWIN (IC95 % par mois d’origine [−3,523 ; −0,806]). Contre contenu statique : −0,322 point, IC [−0,861 ; +0,226] ; contre témoin permuté +0,127 point, IC [−0,815 ; +1,015]. **Les 42 décisions** changées par le masque à coefficients fixes sont toutes survenues hors retournement certifié. Seuls deux changements du modèle complet face à TWIN sont sur les 15 fermetures (une correction, une dégradation). Déplacer les décisions hors clôture donne bien plus de couverture, mais n’améliore pas leur qualité. Aucun motif de retoucher cette famille sur la même évaluation.

[Protocole avant fit](PROTOCOL.md) · [Code](replay.py). Égalité stricte du tableau terminal sous permutation, fixture de futur, précontrôle UTC, deux sorties identiques. Réserve fermée, aucun prix ou choix par origine publié.
