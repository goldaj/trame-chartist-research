# Protocole — transfert horaire du contrôle de stabilité d'orientation

Suite du [test J+1](../20261227_grammar_d1_orientation_stability_gate/REPORT.md), sans retuning. Objectif : vérifier si le signe statistiquement incertain du jour reste également incertain en horaire, où davantage d'observations sont disponibles. Ne pas traiter un nombre d'heures comme autant d'échantillons indépendants.

Même 16 fichiers natifs Bitstamp et blocs chronologiques que le [lot pile H+1](../20261227_h1_nested_stack_support_transport/REPORT.md) : 2018 TRAIN, août–septembre et novembre–décembre 2019 TEST, hashes fixés, reset aux trous, origine t≥15 dans chaque bloc, dernière origine avant la dernière bougie ; même cohorte (8744/2896) ; aucun Binance ni réserve. Signe du close à close t, label t+1.
Huit bras :
- LAST KT, PERSIST, REVERSE, CONSTANT, PREFIX avec les sept retraits 0,7,14,30,90,180,365 **heures**, même convention que J+1 ; ne pas retenir une amorce après coup.
- ERA : vote sur quatre trimestres UTC de TRAIN (dates de clôture cible), repli CONSTANT en égalité. Les quatre sous-modèles comprennent exclusivement leurs cibles de trimestre et les mêmes origines.
- BLOCK-GATE24 et BLOCK-GATE168 : différence empirique des probabilités conditionnelles par signe, bootstrap circulaire TRAIN blocs 24h /168h respectivement, 1000 tirages à graine fixée, bornes 2,5/97,5 identiques au J+1 ; relation positive implique PERSIST, négative REVERSE, sinon CONSTANT. Pas d'abstention. Les deux tailles sont décidées avant calcul ; ne pas choisir la plus favorable.

Rapporter BA sur cohorte commune et descriptivement sur deux tranches TEST, orientations, nombre de préfixes concordants, intervalle TRAIN, réparations, dommages, flips et borne appariée bootstrap stratifié par bloc TEST, 24h/1000 graine fixe. Aucun réglage ni apprentissage intratest. Fixtures nulle et déterministe plus grille et SHA, double exécution exacte CPU 1 thread <60s. Huit bras principaux (et sous-fits qualification) ; les résultats par tranche sont diagnostics, pas des ajustements supplémentaires. Aucun CUT apparié, réserve fermée, aucune promotion, aucun score à 60% confirmé.
