# VALID · Connaître la frontière ne résout pas la mémoire à deux mots

| État réellement connu au départ | Resets sur 4 096 | Probabilité iid avec 25 %, 50 %, 75 % de 1 |
|---|---:|---|
| Rien | 61 | 0,10 % / 1,49 % / 1,47 % |
| Frontière seule | 214 | 0,82 % / 5,22 % / 5,12 % |
| Frontière et dictionnaire 0 | 1 066 | 12,99 % / 26,03 % / 24,61 % |
| Frontière et dictionnaire 1 | 1 066 | 17,61 % / 26,03 % / 22,83 % |

Un dictionnaire initial connu mais pas le dernier symbole fait mieux sous indépendance synthétique ; même alors, trois fenêtres équilibrées sur quatre restent ambiguës. Les deux dictionnaires convergent aussi souvent sous uniforme, mais pas sur les mêmes séquences : changer la fréquence des signes suffit à briser l’égalité. Si l’on ne sait pas si la frontière est réelle, ne pas s’accorder ce contrôle de départ. Deux exécutions identiques, aucune donnée de marché et aucune nouvelle grammaire.

[Protocole](PROTOCOL.md) · [Code](audit.js) · [Métriques](metrics.json)
