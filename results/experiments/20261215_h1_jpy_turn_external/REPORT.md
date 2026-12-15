# H1 — retournements du yen contre CUT

Sur les cohortes complètes, le correcteur fixe obtient **55,32 % contre 56,82 %** en 2020 (8 760 h), puis **53,02 % contre 53,81 %** en 2021 (8 759 h). Réparations/préjudices : 596/726 et 499/569. Deux IC appariés par semaine restent négatifs : gains de −1,50 point (IC95 % −2,24 à −0,72), puis −0,79 point (−1,42 à −0,15). Le Brier est aussi moins bon.

Sur exactement les mêmes heures que le témoin retardé, le token actuel bat le token retardé (53,24 contre 51,92 %, puis 52,18 contre 51,62 %, comparaisons descriptives), mais les deux restent derrière CUT (55,84 % puis 53,95 %). Mieux que le retard ne suffit pas à démontrer une valeur ajoutée. Pas de changement de signe a posteriori.

Source HistData M1 bid, [spécification EST fixe](https://www.histdata.com/f-a-q/data-files-detailed-specification/), fenêtre exacte sans remplissage, embargo 60 s (réception pas mesurée), mutation hors fenêtre sans effet. CUT est fixé par empreinte. Pas de fit ni réserve, prévisions et cours non publiés. [Protocole](PROTOCOL.md), [chiffres](metrics.json), [lecteur WORLD épinglé](../20261215_world_jpy_clock_alias/check.py). Rejeu : `python check.py <archives HistData> <sorties CUT épinglées> <check.py WORLD indiqué>`.
