# WORLD — prêt à contrôler un export ALFRED, premières éditions 2016 non acquises

Quatre tentatives bornées en lecture publique sur les éditions ALFRED datées du **11 février, 24 juin, 9 novembre et 30 décembre 2016** (quatre délais de connexion, **zéro réponse HTTP**). Le moteur public n’a pas donné de table datée exploitable pour ces dates. Cela ne montre pas que l'archive n'existe pas. Pas de demande d’achat, de compte ou de relance sans limite.

En attendant une extraction bornée par date de la sortie [ALFRED « Observations, Initial Release Only »](https://alfred.stlouisfed.org/help/downloaddata), le [joint de premières éditions](first_vintage_join.py) est prêt à prendre deux itérables de lignes normalisées. Il n’importe aucune côte de marché et se teste hors réseau, `python first_vintage_join.py`. Six contrôles passent :

- Une paire n'existe pas tant que la jambe la plus lente n'est pas disponible ; un passage à 23 h 59 ne reçoit pas la valeur.
- Les jambes portent le **même jour de référence** et la date de disponibilité est leur plus tardif lendemain UTC. Couple ancien conservé avec âge croissant en l’absence de nouveauté.
- Une révision n’écrase pas une première édition ; deux valeurs contradictoires pour la première édition sont rejetées.
- Les origines réservées sont rejetées et les coordonnées réservées sont exclues avant de transformer leurs valeurs.

Ce n'est pas une garantie de réception horaire. Suivant la [documentation ALFRED](https://alfred.stlouisfed.org/help), les dates d’édition peuvent provenir de la source, du distributeur ou, à défaut, de la première présence dans la base ; ne pas assimiler ces trois horloges. Les [quatre observations fraîches de l’autre petit lot](../20261214_world_vix_alfred_vintage_pair/REPORT.md) ne suffisent pas pour un ajustement. État de la piste : outillage validé sur fixtures, acquisition manquante pour 2016, aucun score ni donnée BTC ouverte.
