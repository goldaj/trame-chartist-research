# Relecture étendue 013 — rangs 241–260

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 17 historiques de marché et trois qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 241. [20261207_s3r_d1_adsvintage](../../../results/experiments/20261207_s3r_d1_adsvintage/REPORT.md): Qualification ADS interrompue au plafond de transfert, aucune feuille ni millésime ; ne pas relancer cette archive.
- 242. [20261207_s3r_d1_amphead](../../../results/experiments/20261207_s3r_d1_amphead/REPORT.md): Prévision auxiliaire d'amplitude : mêmes décisions que les témoins désactivé et tourné, probabilités seulement marginalement différentes ; aucun gain.
- 243. [20261207_s3r_d1_antiphony](../../../results/experiments/20261207_s3r_d1_antiphony/REPORT.md): Accents de réponse géométriquement distincts en fixture, overlay quasi inerte, mêmes décisions que TWIN.
- 244. [20261207_s3r_d1_antipode](../../../results/experiments/20261207_s3r_d1_antipode/REPORT.md): Cosinus signés sur demi-journées homologues (miroir/amplitude), témoins rotation et agrégation ; pas de gain, capacité de correction limitée.
- 245. [20261207_s3r_d1_arcbend](../../../results/experiments/20261207_s3r_d1_arcbend/REPORT.md): Différences secondes de rendements normalisés, témoins marges et réordonnancement ; pas de gain attribuable.
- 246. [20261207_s3r_d1_attentionbiling](../../../results/experiments/20261207_s3r_d1_attentionbiling/REPORT.md): Vues Wikimedia BTC/or par langue : divergence de direction des ratios ; aucune preuve de disponibilité historique ni prédiction BTC.
- 247. [20261207_s3r_d1_attentionflip](../../../results/experiments/20261207_s3r_d1_attentionflip/REPORT.md): Pilote bilingue Wikimedia : rapports de consultation différents, publics non nécessairement disjoints ; aucun fit ni causalité démontrée.
- 248. [20261207_s3r_d1_backstitch](../../../results/experiments/20261207_s3r_d1_backstitch/REPORT.md): Comparaison des chemins quotidiens normalisés : dérives d'ordre réductibles aux extrémités, simultanéité distingue chemins de même terminal ; aucun gain.
- 249. [20261207_s3r_d1_bend](../../../results/experiments/20261207_s3r_d1_bend/REPORT.md): Queues hautes/basses : plus de dimensions et bascules ne suffisent pas, distinction rang observé et copies linéaires ; pas de gain.
- 250. [20261207_s3r_d1_birthmark](../../../results/experiments/20261207_s3r_d1_birthmark/REPORT.md): Homologues des sessions de six heures précédentes, rangs relatifs et témoins regroupés/décalés ; pas de gain.
- 251. [20261207_s3r_d1_blockpulse](../../../results/experiments/20261207_s3r_d1_blockpulse/REPORT.md): Blocs et transactions par bloc : cadence et charge séparées, lag nominal ne prouve disponibilité ; difficulté non acquise, pas de gain. Coin Metrics historique, sans nouvelle réutilisation.
- 252. [20261207_s3r_d1_breathing](../../../results/experiments/20261207_s3r_d1_breathing/REPORT.md): Cohérence du chemin multi-pas par demi-journée, témoins permutation et amplitude ; pas de gain.
- 253. [20261207_s3r_d1_bridgebend](../../../results/experiments/20261207_s3r_d1_bridgebend/REPORT.md): Courbure point milieu/extrémités multirayons, témoins signes seuls/phase ; Brier et direction dissociés, pas de gain.
- 254. [20261207_s3r_d1_bulkhead](../../../results/experiments/20261207_s3r_d1_bulkhead/REPORT.md): Traversées de niveaux fixés avant la journée, rotation conservant terminal ; aucun avantage face au socle.
- 255. [20261207_s3r_d1_bulktail](../../../results/experiments/20261207_s3r_d1_bulktail/REPORT.md): Poids d'amplitude uniquement TRAIN, contrôle uniforme et amplitude inverse ; aucune supériorité au socle.
- 256. [20261207_s3r_d1_caldera](../../../results/experiments/20261207_s3r_d1_caldera/REPORT.md): Rupture d'amplitude coupure adaptative proche du fixe, âges aux bords fréquents ; une frontière détectée ne prouve pas un régime durable.
- 257. [20261207_s3r_d1_capillary](../../../results/experiments/20261207_s3r_d1_capillary/REPORT.md): Mémoire saturante : Brier amélioré sans direction, témoin non plafonné meilleur descriptivement.
- 258. [20261207_s3r_d1_carrychoir](../../../results/experiments/20261207_s3r_d1_carrychoir/REPORT.md): Financement perpétuels BTC/ETH Binance : amplitude relative de changements, contrôle signes/rotation ; pas de gain. Aucun nouvel accès ni réutilisation.
- 259. [20261207_s3r_d1_carryshape](../../../results/experiments/20261207_s3r_d1_carryshape/REPORT.md): Résidus détendancés triés vs appariement horaire et référence décalée ; pas de gain, témoin ancien plus fort.
- 260. [20261207_s3r_d1_chronopath](../../../results/experiments/20261207_s3r_d1_chronopath/REPORT.md): Alignement activité réseau/prix, séparation des fréquences et retard ; date d'archive n'établit pas réception ni absence de révision, pas de gain.

## Patterns utiles

- AMPHEAD et ANTIPHONY montrent qu'un objectif auxiliaire ou une représentation distincte peuvent ne modifier **aucune** décision. Tester d'abord l'incrément de décisions, puis son utilité.
- BACKSTITCH réduit analytiquement les dérives d'ordre aux extrémités ; la simultanéité est une information différente. ARCBEND/BRIDGEBEND/BREATHING/ANTIPODE ne confirment pas de gain malgré des fixtures distinctives.
- BEND et BULKTAIL distinguent capacité nominale et gain effectivement transférable ; CALDERA montre que l'horloge de rupture peut vérifier une fixture tout en reproduisant presque le fixe.
- ATTENTIONBILING/ATTENTIONFLIP documentent une différence entre publics linguistiques, pas un effet financier. BLOCKPULSE/CHRONOPATH et CARRYCHOIR imposent un contrôle de disponibilité de la source ; ne pas réutiliser les données historiques non qualifiées.
