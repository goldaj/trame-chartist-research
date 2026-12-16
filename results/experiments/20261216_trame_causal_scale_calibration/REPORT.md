# TRAME — Calibrer l'échelle d'un token avec le passé seul

**Test synthétique, pas un score BTC.** Après [le test à échelle connue](../20261216_trame_order_amplitude_factorization/REPORT.md), question : connaît-on assez tôt l'échelle pour corriger le token sans retirer une information utile ?

Protocole fixé avant calcul : 5 graines, 4 096 lignes TRAIN et 8 192 MONITOR par graine et scénario ; aucun ajustement sur les réponses de MONITOR. Échelle 1 sur TRAIN, puis alternance ×0,6/×1,9 par blocs de 32 ou 256 sur MONITOR. Réponse plantée = XOR de l'ordre et de l'amplitude latente, ou de l'amplitude absolue ; témoin nul indépendant, bruit de réponse 20 % pour les deux mécanismes. Comparer ordre seul, token joint au seuil médian TRAIN figé, token joint avec médiane des **64 observations précédentes** (sans la courante), et même médiane décalée d'un bloc complet. Même table mince entraînée séparément pour chaque représentation. Échauffement initial exclu du TRAIN de tous les modèles. Pas de sélection de durée ou graine après observation.

Balanced accuracy moyenne des cinq graines :

| Mécanisme / durée | Joint figé | Joint causal | Joint retardé |
|---|---:|---:|---:|
| Amplitude latente / 32 | 53,15 % | 54,00 % | 53,98 % |
| Amplitude latente / 256 | 53,39 % | 72,65 % | 52,53 % |
| Amplitude absolue / 32 | 79,64 % | 76,57 % | 76,58 % |
| Amplitude absolue / 256 | 79,64 % | 57,18 % | 75,25 % |
| Nul / 32 | 50,17 % | 50,26 % | 50,06 % |
| Nul / 256 | 49,99 % | 49,82 % | 49,99 % |

Pour l'amplitude latente avec blocs de 256, le causal fait **50,81 % sur les 16 premières origines** de chaque régime et **74,10 % ensuite**. Rien ne lui indique qu'un changement vient d'avoir lieu. Pour les blocs rapides il ne fait pas mieux que le témoin retardé. Et quand le seuil absolu est lui-même informatif, normaliser le détruit en bonne partie. Le changement de seuil n'est donc pas une amélioration universelle.

Avant transfert : conserver simultanément un champ invariant et un champ absolu, inclure l'âge/l'incertitude d'échelle, comparer avec les mêmes heures et la même complexité, puis sélectionner *avant* une période indépendante. Ne pas choisir rétrospectivement « lent » ou « rapide » en regardant les étiquettes. Reproduire : `node audit.js`. Aucun prix, signal, compte de marché, GPU ni réserve utilisé.
