# GRAM · Convertir l’ancre, pas les mots déjà émis

Sur **6 561 trajectoires synthétiques**, un split 4:1 connu au bon instant peut être absorbé dans l’état du segment en cours. Convertir l’ancre, sans modifier les mots, donne **zéro écart de transcription** face à la même trajectoire dans une unité constante. On a vérifié **59 049 préfixes** et la symétrie par réflexion des rendements logarithmiques.

Ne rien corriger change la transcription sur **6 021/6 561** trajectoires. Réinitialiser même quand le split est connu l’altère sur **3 398/6 561** : on perd de la distance déjà parcourue avant l’opération. Le contrôle « base inconnue » met le segment en attente et n’émet aucun signe à partir du split ; la reprise sur une base certifiée n’est pas exercée dans cette fixture. Ces proportions ne sont pas des fréquences de marché.

Pour une source dont la convention est attestée, cette transformation complète le [contrôle des indicateurs](../20261211_valid_split_indicator_state/REPORT.md), mais vise les frontières et la stabilité des mots, pas les sorties EMA. Pas de prédiction ni de score marché. [Protocole](PROTOCOL.md) · [Code](unit_transcript.cjs).
