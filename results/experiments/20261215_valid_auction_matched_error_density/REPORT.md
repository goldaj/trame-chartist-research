# VALID — Les adjudications ne concentrent pas davantage d’erreurs que des dates comparables

Les plafonds [H+1](../20261215_h1_treasury_fresh_event_budget/REPORT.md) et [J+1](../20261215_d1_treasury_first_week_capacity/REPORT.md) sont reproduits. Pour chaque fenêtre de 2021, le témoin conserve le mois, le jour de semaine, l’heure UTC et la longueur, mais varie l’ancre. Les deux colonnes donnent **le gain maximum si on connaissait les réponses**, en points de précision équilibrée.

| Fenêtre | Dates réelles | Témoin médian | P95 du témoin | Témoins ≥ réel |
|---|---:|---:|---:|---:|
| H+1, 1 h | 0,057 | 0,080 | 0,104 | 88,2 % |
| H+1, 24 h | 1,459 | 1,493 | 1,606 | 69,7 % |
| J+1, 1 jour | 0,829 | 1,097 | 1,645 | 74,0 % |
| J+1, 7 jours | 10,444 | 10,136 | 11,795 | 37,5 % |

Même le contraste hebdomadaire, dont le plafond dépasse 60 %, est banal face à des fenêtres comparables. Sur les quatre contrastes, le rang supérieur Bonferroni plafonne à 1. Les 4 096 configurations réassemblent les mêmes douze événements sur des dates alternatives, elles ne sont pas autant d’événements indépendants. Le garde de fin de mois fait passer la semaine D1 à 3–4 ancres par mois. Chaque fenêtre conserve ses origines d’un seul tenant et ne chevauche pas un autre événement. L’horloge ne mesure pas la réception historique réelle et le témoin n’est pas une randomisation causale. Si l’on poursuit, qualifier une surprise réellement observable et augmenter le nombre d’annonces indépendantes, pas la longueur choisie après observation.

Rejeu sous verrou VALID depuis la racine des packs, un fil : `python check.py index.json`. [Protocole](PROTOCOL.md) · [Garde préenregistrée](SUPPORT.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée ; aucun entraînement.
