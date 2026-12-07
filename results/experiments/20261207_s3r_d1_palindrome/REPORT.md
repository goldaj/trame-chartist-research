# D1-218 PALINDROME : le miroir autour de midi ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_218_PALINDROME.md), gelé à `e167346d76268c3357e0afbe2f33a8baaca30988`. Le mot quotidien combine six champs symétriques (trois bandes de quatre paires, produits signés et contrastes d’amplitude). Référence D1-38 TWIN reproduite exactement, 1 826 jours Bitstamp 2017–21, cinq plis annuels, embargo 20 jours.

| Bras | Direction équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Miroir | 53,927 % | 0,248024 | 192 |
| Moitiés alignées | 53,639 % | 0,247568 | 235 |
| Miroir décalé de 5 h | 53,868 % | 0,247970 | 192 |

Différence miroir – TWIN −0,593 point ; IC95 % par mois [−2,166 ; +0,975] points ; deux années sur cinq gagnées. Aucun gain qualifié, même si les champs changent 10,5 % du poids équilibré. Le contrôle sans miroir calibre légèrement mieux mais prédit moins bien la direction. Les témoins n’utilisent ni données futures ni résultat des journées réservées.

Rejeu CPU `python -m research.s3r_d1.palindrome_d1_218 --out daily218`, deux fichiers agrégés identiques et sorties privées identiques. Fixtures de miroir, rotation, causalité, invariance d’échelle et coupure temporelle. Aucun prix ni vecteur privé publié. Pas de test confirmatoire.
