# D1-825 · CARRYFRACTURE

Deux compteurs entiers résument le corps et l’asymétrie des mèches. La coupure survient quand les unités en base 4 inversent leur ordre après une retenue d’un seul compteur, alors que les cumuls complets ne changent pas d’ordre. Exemple : (3,2) devient (4,2) ; les unités passent de (3,2) à (0,2), le classement complet reste le même. Vérifié par une simulation scalaire de 100 mots, y compris les cumuls négatifs, et par le test d’extension du préfixe.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, inversion des restes par retenue exclusive | 1 805 (98,85 %) | 53,418 % | 53,478 % |
| M5, même règle | 1 726 (94,52 %) | 51,817 % | 53,088 % |
| M1, première retenue exclusive seule | 1 826 | 52,129 % | **54,358 %** |
| M1, première inversion des restes seule | 1 826 | 52,741 % | 52,970 % |
| TWIN gelé | — | 54,521 % | 54,521 % |

Le filtre spécialisé émet en moyenne plus tard (39,6 min depuis le début de la fenêtre six heures, contre 4,7 min pour le premier changement de quotient). Il procède à 1 069 fermetures TRAIN anciennes contre 547 en TRAIN court. Sur les 1 826 mêmes origines, **−1,043 point contre TWIN** (IC95 % par mois **[−2,659 ; +0,667]**). Le témoin plus simple se rapproche du score de référence sans le dépasser. Aucune preuve que l’ordre des unités constitue un signal de direction.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/carryfracture_d1_825.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
