# Coinbase H+1 : 1 304 nouvelles heures potentiellement appariables

Quatre fenêtres fixes de deux semaines, en juillet et octobre 2020 et 2021, livrent **1 344 bougies horaires valides** : 336 par fenêtre. Huit requêtes au total, huit chevauchements identiques, quatre bougies hors fenêtre écartées, aucun trou ou conflit sur les heures demandées.

Cela ajoute **1 304 origines potentielles** au support Coinbase du test H+1 (326 par bloc). Ces mois n'étaient pas dans les 20 anciens blocs, et une origine ne compte ici qu'avec les 11 heures contiguës nécessaires aux deux versions, fraîche et retardée. C'est l'empreinte horaire côté Coinbase croisée avec les dates de CUT : **le prix Bitstamp et les latences de réception n'ont pas encore été contrôlés origine par origine**, et aucun modèle n'a tourné. Pas de score ni de preuve que le plafond augmente de façon utile ; la prochaine étape est l’appariement complet, puis le rejeu strict du modèle déjà gelé.

[Protocole avant récupération](PROTOCOL.md), [code](run.py), [inventaire et empreintes](metrics.json), deux rapports de contrôle identiques à partir du cache. Empreinte de l'inventaire : 659f22f1ad03f8916f66b2d33407ac64e47434c67d87018c3e4531c775a6a668. Les réponses et les prix ne sont pas publiés. Aucun accès à la réserve 2022–26.
