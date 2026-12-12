# Blocs Bitcoin : ni MTP ni l'horloge de confirmation ne coïncident avec l'heure déclarée

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Six pages de l'[API Esplora](https://github.com/blockstream/esplora/blob/master/API.md), deux par ancre et aucune relance. **60 blocs** de 2020/21 disjoints de la [première sonde autour de 700 000](../20261212_world_chain_clock_consensus_probe/REPORT.md). Les parentés internes aux trois lots passent, MTP reconstitué 30/30 ; pas d'inversion des timestamps observée dans ces trois petites fenêtres. Cela n'établit pas l'ordre global des timestamps.

| Ancre | Créneau de MTP différent du timestamp | Écart médian timestamp−MTP | Créneau différent avec proxy à six descendants | Délai médian de ce proxy |
|---|---:|---:|---:|---:|
| 630 000 | 19/20 | 3 911 s | 14/14 | 5 084,5 s |
| 680 000 | 20/20 | 4 501,5 s | 14/14 | 5 732 s |
| 710 000 | 16/20 | 2 539,5 s | 13/14 | 4 386,5 s |

Dans **41/42** cas, la fenêtre H1 change avec la garde de six descendants ; le MTP change déjà de fenêtre sur **55/60** sans la garde. Le calcul du maximum cumulatif et celui du maximum entre bloc et sixième descendant coïncident 42/42 sur ces lots, sans garantir cette égalité dans d'autres périodes ou un préfixe plus long. **Le MTP est une horloge de consensus rétrospective, pas un horodatage de réception.** Ça justifie de traiter toutes ces horloges comme variantes distinctes, pas de choisir celui qui donne le meilleur score après examen.

Rejeu `python check.py DOSSIER` avec les six `HAUTEUR.json` de `https://blockstream.info/api/blocks/HAUTEUR`. Le script imprime empreintes et agrégats, aucune adresse, transaction individuelle, prévision BTC ou donnée réservée.