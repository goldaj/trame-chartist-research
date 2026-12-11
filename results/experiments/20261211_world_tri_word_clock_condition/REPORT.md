# WORLD · L’horloge seule n’apporte presque rien à la prévision du mot marché

Sur **207 mots**, produit marginal **3,952680 bits/mot**, durée du dernier mot **3,950576**, durée décalée **3,960313**, Markov **4,158919**. Même exactitude avec ou sans condition d’horloge (**14,01 %**). L’écart brut de **0,0021 bit** n’établit pas de gain : les 43 dernières durées atypiques portent plus que le très léger écart total, les 164 durées ordinaires n’y gagnent pas.

Une même ligne initiale sans horloge décalée retirée de chaque apprentissage, donc **119** au lieu de **120** transitions ; aucun changement de MONITOR. Aucune durée future utilisée par le prédicteur, seulement par l’audit secondaire. Deux relectures identiques. Ce n’est pas le score directionnel du BTC.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_tri_word_clock_condition.py) · [Métriques](metrics.json)
