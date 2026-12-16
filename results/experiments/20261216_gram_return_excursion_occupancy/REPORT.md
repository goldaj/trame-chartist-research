# GRAM — Compter les retours ne suffit ni pour l’occupation ni pour la durée

Sur 6 561 chemins synthétiques de huit pas, on distingue (1) être resté à l’ancre, (2) en revenir après une excursion, (3) avoir une excursion encore ouverte. Les mesures de la table sont la part des chemins dont la classe est déterminée sans ambiguïté par leur token, non une prédiction d’un chemin futur.

| Encodage | Cellules | Classe d’occupation | Classe de dernière durée close |
|---|---:|---:|---:|
| Racine | 171 | 25,68 % | 44,28 % |
| Racine + bit d’occupation | 227 | 100,00 % | 46,53 % |
| Racine + bit de durée | 251 | 29,37 % | 100,00 % |

Exemple : les chemins `1 0 -1 -1 -1 -1 -1 -1` et `1 -1 -1 0 -1 -1 -1 -1` ont les mêmes extrêmes, la même valeur finale, le même nombre de retours et **1** clôtures à l’ancre. Leur dernière excursion close dure pourtant **3** et **2** pas. Aucun ajout testé ne modifie les longueurs des excursions déjà closes.

Pour TRAME, séparer le nombre d’entrées, l’occupation et la durée close au lieu de prendre leur corrélation pour une identité. Une excursion encore ouverte porte son âge actuel, jamais sa durée finale. Simple preuve de séparabilité du codage, aucune conclusion de marché.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
