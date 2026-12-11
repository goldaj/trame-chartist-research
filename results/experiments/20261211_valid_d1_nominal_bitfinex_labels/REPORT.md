# VALID · Échanger seulement le marché de la cible nominale J+1

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_nominal_bitfinex_labels.py). Deux replays identiques et même modèle gelé que le [transfert Bitfinex](../20261211_valid_d1_nominal_bitfinex/REPORT.md). Les 730 dates et les prévisions sont inchangées ; seule l'étiquette haussier/baissier vient ici du marché Bitfinex au lieu du marché Bitstamp. La décision utilise le même seuil canonique de référence.

| Bras | Cible Bitstamp | Cible Bitfinex |
| --- | ---: | ---: |
| TWIN | 56,403 % | 56,661 % |
| Variables et masque Bitstamp | 57,835 % | 58,101 % |
| Variables et masque Bitfinex | 57,458 % | 57,720 % |

- Les deux cibles diffèrent lors de **8 / 730 séances (1,10 %)**. Les huit ont un rendement de magnitude ≤10 pb sur au moins un marché ; sept ont ≤25 pb sur les deux. Aucun de ces jours n'a été écarté pour le calcul.
- Sur la cible Bitfinex, l'approche Bitfinex gagne **+1,059 point** brut contre TWIN, IC95 % apparié [−0,149;+2,295] points ; après comparaisons multiples, borne inférieure −0,417 point. Le résultat ressemble à celui obtenu avec la cible Bitstamp, mais n'établit toujours pas de gain hors période.
- C'est une sensibilité au choix de l'exchange, pas une deuxième expérience temporelle. Aucune réestimation, aucune promotion et aucune consultation de la réserve.

[Métriques](metrics.json).
