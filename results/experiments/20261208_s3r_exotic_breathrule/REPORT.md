# H1-636 BREATHRULE — le segment change de durée en fonction du début

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/breathrule_h1.py) · [Précédent H1-419](../20261207_s3r_exotic_grammarshift/REPORT.md)

Cette variante du découpage à état choisit le type une fois sur les quatre premiers corps, puis lit huit bougies sans réécrire les mots clos. Le témoin choisit la règle depuis deux corps seulement, et deux règles constantes séparent le gain de l'alternance de celui de la répétition. Un fragment encore ouvert garde son âge observé et aucune durée future.

Le choix diffère du témoin dans **16 242 / 43 056** fenêtres ajustées (37,7 %) et fait changer **305 décisions**. 28 205 fenêtres portent une queue ouverte (65,5 %), et 107 806 fermetures existent dans des fenêtres qui se recouvrent.

| Bras | Précision équilibrée |
|---|---:|
| Routage par quatre bougies | 55,562 % |
| Routage par deux | 55,599 % |
| Toujours répétition | 55,591 % |
| Toujours alternance | 55,551 % |
| Marges sans parse | 55,632 % |
| CUT | 55,714 % |

Face à CUT, −0,152 point, IC mensuel 95 % [−0,265 ; −0,038]. Brier du candidat 0,245646, ni plus précis ni mieux calibré que CUT. La modification des frontières est réelle, mais n'ajoute pas de performance. Deux replays exacts ; aucune réserve.
