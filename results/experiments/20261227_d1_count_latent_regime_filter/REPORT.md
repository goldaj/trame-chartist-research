# Filtre de régime latent COUNT J+1

[Protocole](PROTOCOL.md) gelé au commit a48cae30475949ce71dcc63ff61314d750086ae6. 4 experts fixes et 7 filtres/témoins, 33 rejeux. Fixtures PASS, 16 SHA, aucune réserve. Vraisemblances Bernoulli sous prior égal : pseudo-filtre de mélange, pas de régime économique identifié. Mise à jour après label connu, délai contrôle de 30 jours strict. BA en %.

| Fenêtre | LAST | FULL/OLD | NEW | SOFT0 | SOFT365 | SOFT30 | SOFT7 | SOFT2 | HARD30 | LAG30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020–2021 | 57.362 | 59.011 | 51.341 | 59.011 | 58.961 | 59.492 | 58.713 | 59.011 | 57.981 | 59.011 |
| 2020–2020 | 59.651 | 59.829 | 50.217 | 59.829 | 59.651 | 59.710 | 58.677 | 59.829 | 60.478 | 59.829 |
| 2021–2021 | 55.642 | 58.478 | 52.421 | 58.478 | 58.478 | 59.532 | 58.994 | 58.478 | 55.758 | 58.478 |

SOFT30 **59,492 %** vs OLD59,011 (+0,481 pp, borne −0,156 pp). En 2021 59,532 % mais borne −0,270 pp ; en 2020 59,710 % sous OLD59,829. HARD30 perd (57,981 % ensemble). SOFT0, SOFT2 et LAG30 mêmes décisions que OLD, le poids du régime peut changer sans changer la direction. NLL équilibrée SOFT30 .687494 contre OLD .684138, donc direction nominalement meilleure mais probabilités moins bonnes. SOFT30 laisse NEW majoritaire 208 fois, 60 bascules ; aucune preuve de gain. [Agrégats par classe](metrics.json), [code](run.py), pas de sélection du hazard ni promotion, aucun prix/cas/poids publié.
