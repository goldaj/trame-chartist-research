# GRAM · Contrat partagé pour grammaires à plusieurs échelles

Suite au [rejeu D1-1200](../20261211_valid_d1_close_clock_replay/REPORT.md), réutiliser l'agrégateur canonique plutôt que réécrire un lecteur qui mélange ouverture et clôture. Les entrées représentent l'heure de clôture ; une agrégation à (E) couvre ((E-W,E]), avec toutes les heures, puis les champs des différentes échelles s'associent par **clôture égale**. Un token n'a pas accès à la dernière bougie tant qu'elle n'a pas été close.

Fixture envoyée au véritable agrégateur : 24 heures directes et quatre groupes de 6 heures produisent les mêmes OHLCV et les mêmes clôtures pour les cinq journées. Une heure manquante exclut uniquement la bonne journée. Modifier tous les prix après la coupure ne change aucune barre d'entrée avant ou à la coupure. Le test doit rester dans le chemin d'appel du futur modèle ; un test externe sur un autre agrégateur ne suffit pas.

[Utilitaire réutilisable](../../../research/trame_parallel/gram_utc_multiscale_cut_contract.py) · [Résultats de fixture](metrics.json). Deux exécutions identiques ; aucun fit ni nouvelle grammaire canonique décomptée.
