# H+1 : composition du TRAIN à taille égale

[Protocole](PROTOCOL.md) gelé au commit 9475aae24323bf4467373deb412c9b88044a8ebe. 21 fits, 42 rejeux, fixtures PASS et 16 hashes, même cohorte horaire. FULL 8751, chaque Q et MIX/RANDOM 2148, effectifs bruts des trimestres 2151/2184/2208/2208. BA en %.

| TRAIN | LAST août–sept | BAG | WORD | LAST nov–déc | BAG | WORD |
|---|---:|---:|---:|---:|---:|---:|
| FULL | 54.903 | 51.316 | 54.117 | 57.119 | 54.415 | 53.724 |
| Q1 | 54.903 | 52.319 | 54.037 | 57.119 | 52.718 | 49.555 |
| Q2 | 54.903 | 51.316 | 51.703 | 57.119 | 54.415 | 51.403 |
| Q3 | 54.903 | 51.316 | 51.010 | 57.119 | 54.415 | 52.436 |
| Q4 | 54.903 | 51.316 | 50.833 | 57.119 | 54.415 | 51.206 |
| MIX | 54.903 | 51.311 | 51.640 | 57.119 | 54.415 | 52.025 |
| RANDOM | 54.903 | 51.316 | 51.028 | 57.119 | 54.415 | 52.069 |

LAST reproduit **exactement les mêmes décisions** sur 2910 heures pour les sept menus ; le signe local n'a pas la même fragilité que COUNT J1. BAG presque identique (sauf Q1, MIX sur la première fenêtre). WORD en revanche 54,117/53,724 % avec FULL ; aucun menu à 2148 ne le dépasse sur les deux fenêtres. Q1 presque FULL sur août–sept (54,037), mais 49,555 % en nov–déc. Aucun gain avec borne positive vs FULL. Le besoin de données pour les mots riches et l'éventuel changement de régime restent confondus ; cette comparaison montre simplement que réduire ou reconstituer un TRAIN à 2148 sur ces dates ne suffit pas. Ne pas choisir un trimestre ex post. [Métriques](metrics.json), [code](run.py), pas CUT apparié, réserve fermée, aucune promotion.
