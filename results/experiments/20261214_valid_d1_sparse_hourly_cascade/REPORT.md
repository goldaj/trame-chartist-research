# VALID · Les anticipations H+1 n’ajoutent aucune décision au trio J+1 historique

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

Les experts OILSYNC, SWITCHBACK et ARCBEND sont indépendants du choix de routeur et conservent leurs seuils originaux. Ajustement sur 239 désaccords admissibles de 2017–2019. Sur 366 puis 365 origines de suivi, 55 puis 35 désaccords sont admissibles au même titre pour les quatre bras. Comparaison sur la grille entière avec repli TWIN.

| Mesure | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Contexte J+1 seul | 57,283 % | 53,356 % |
| Ajout de l’accord H+1 ou cascade entière | 57,283 % | 53,356 % |
| Cascade H+1 retardée de 7 jours | 56,033 % | 54,506 % |
| Borne basse mensuelle de la cascade entière contre TWIN | −2,108 pt | −3,879 pt |

**Zéro décision changée** par l’ajout de la cascade par rapport au contexte seul (y compris les dates des bascules). Les probabilités de routage changent : l’AUROC sur les désaccords admissibles baisse de 0,627 à 0,618 puis de 0,409 à 0,370. Le retard modifie 10 puis 8 décisions par rapport au contexte, mais ne bat pas TWIN. À nombre de bascules imposé par mois et signe TWIN, 25,34 % puis 76,27 % des placebos égalent ou dépassent la cascade réelle. Aucune promotion : le résultat exploratoire du premier menu ne se généralise pas à ce trio.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py TWIN.npz OILSYNC.npz SWITCHBACK.npz ARCBEND.npz CUT.npz` ; empreintes dans le code. Aucune prédiction unitaire, aucun prix, aucun ordre, réserve fermée.
