# Cycle 15 · CALENDAR : d’où vient le gain de l’horloge ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/fbc2f5c1cf566031c11f13c7af8eb4c0c69312e6/research/s3r_exotic/PROTOCOL_15_CALENDAR.md). 43 800 origines H1 regroupées sur cinq plis 2017–21 déjà étudiés. Mêmes coupures, mêmes modèles Ridge et mêmes seuils par pli que TIDE-CHECK. Les prédictions du bras complet et des témoins historiques sont **identiques** à celles du cycle 12.

| Données ajoutées à ORBIT-4 | Direction équilibrée regroupée | Brier |
|---|---:|---:|
| Aucune | 54,70 % | 0.246918 |
| Heure UTC, sans jour de semaine | **55,01 %** | 0.246913 |
| Jour de semaine et week-end seuls | 54,74 % | 0.246909 |
| Bloc complet | **55,01 %** | 0.246903 |
| Bloc complet avec heure déphasée selon la date | 54,67 % | 0.246916 |

Heure vs ancre : +0,31 pp, IC apparié mensuel regroupé [0,11 ; 0,49]. Semaine vs ancre : +0,03 pp, IC [−0,14 ; +0,20]. Le bloc complet dépasse la semaine seule (IC +0,05 à +0,48 pp) et le bloc horloge déphasée (IC +0,16 à +0,51 pp), mais ne dépasse pas l'heure seule (IC −0,14 à +0,13 pp). L'heure UTC explique donc l'essentiel du point exploratoire ; la semaine n’ajoute pas de contribution nette. Ces intervalles proviennent de périodes déjà réutilisées, aucun 60 % atteint ou confirmé.

Contrats : parité avec le cycle 12 sur les cas et les seuils, colonnes semaine du placebo inchangées, absence de chevauchement de cibles. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.calendar_check --out exotic15` (Python 3.12.16 / NumPy 2.3.5). [Métriques et empreintes](metrics.json), cas bruts hors Git.

**Suite** : adopter ORBIT + les quatre canaux de l'heure comme repère frugal (sans conclure à un effet indépendant) et tester les états de réaction annoncés après ATLAS. Séparer les signaux du prix d'un effet de session.
