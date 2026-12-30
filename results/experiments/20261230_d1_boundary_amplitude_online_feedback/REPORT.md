# Retour causal du label sur amplitudes frontales — BTC J1

**Verdict : non promu.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/tree/8a8567f4ebd1ef9015d59b70f24d99c5397b13c1/results/experiments/20261230_d1_boundary_amplitude_online_feedback/), 120/120 BA statiques du parent exactes, 168 modes supplémentaires (42 gels et 126 actualisations), 288 évaluations/rejeux. Une amélioration sur le propre modèle gelé reste possible ; elle ne signifie pas un gain face au modèle simple, ni une utilité spécifique du dernier label. La réserve reste fermée.

## BTC récent (2020–21)

| Règle | Mode | BA % | Borne gain gel (pp) | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Soutien /731 | R/D vs gel |
|---|---|---:|---:|---:|---:|---:|---:|
| LAST | FROZEN-TC | 57,362 | 0,000 | 0,000 | 1,056 | 731 | 0/0 |
| COUNT8 | FROZEN-TC | 53,069 | 0,000 | -7,757 | -0,397 | 731 | 0/0 |
| END-AMP | FROZEN-TC | 51,442 | 0,000 | -9,533 | -4,651 | 731 | 0/0 |
| MID-AMP | FROZEN-TC | 50,023 | 0,000 | -11,389 | -6,629 | 731 | 0/0 |
| SIGNED-AMP | FROZEN-TC | 57,022 | 0,000 | -2,022 | 0,418 | 731 | 0/0 |
| FLUX-AMPMAG | FROZEN-TC | 51,025 | 0,000 | -11,141 | -6,636 | 729 | 0/0 |
| AMP-PAIR | FROZEN-TC | 55,735 | 0,000 | -3,536 | -0,517 | 731 | 0/0 |
| LAST | EXPAND | 57,362 | 0,000 | 0,000 | 1,056 | 731 | 0/0 |
| COUNT8 | EXPAND | 53,069 | 0,000 | -7,757 | -0,397 | 731 | 0/0 |
| END-AMP | EXPAND | 54,365 | 0,270 | -5,531 | -1,999 | 731 | 87/61 |
| MID-AMP | EXPAND | 52,984 | 0,479 | -7,105 | -3,391 | 731 | 96/90 |
| SIGNED-AMP | EXPAND | 56,718 | -1,073 | -2,567 | -0,006 | 731 | 3/6 |
| FLUX-AMPMAG | EXPAND | 53,109 | -0,988 | -7,405 | -3,968 | 729 | 75/59 |
| AMP-PAIR | EXPAND | 55,735 | 0,000 | -3,536 | -0,517 | 731 | 0/0 |
| LAST | ROLL180 | 57,362 | 0,000 | 0,000 | 1,056 | 731 | 0/0 |
| COUNT8 | ROLL180 | 51,953 | -5,021 | -8,464 | -4,880 | 731 | 163/167 |
| END-AMP | ROLL180 | 53,994 | -1,722 | -5,448 | -2,457 | 624 | 153/128 |
| MID-AMP | ROLL180 | 54,077 | -0,028 | -5,427 | -2,532 | 711 | 172/145 |
| SIGNED-AMP | ROLL180 | 56,673 | -3,109 | -2,606 | 0,327 | 583 | 73/83 |
| FLUX-AMPMAG | ROLL180 | 53,771 | -1,827 | -5,609 | -2,736 | 374 | 174/158 |
| AMP-PAIR | ROLL180 | 53,575 | -4,864 | -6,057 | -3,010 | 610 | 84/101 |
| LAST | DELAY7 | 57,362 | 0,000 | 0,000 | 1,056 | 731 | 0/0 |
| COUNT8 | DELAY7 | 51,347 | -5,506 | -8,885 | -5,478 | 731 | 157/167 |
| END-AMP | DELAY7 | 55,098 | -0,673 | -4,738 | -1,557 | 617 | 160/127 |
| MID-AMP | DELAY7 | 54,203 | -0,021 | -5,091 | -2,205 | 711 | 174/146 |
| SIGNED-AMP | DELAY7 | 57,423 | -2,074 | -1,691 | 1,082 | 581 | 75/80 |
| FLUX-AMPMAG | DELAY7 | 53,097 | -2,574 | -6,425 | -3,334 | 377 | 172/160 |
| AMP-PAIR | DELAY7 | 54,203 | -3,817 | -5,421 | -2,638 | 613 | 85/97 |

LAST ajusté reste 57,362 % dans les quatre modes. END-AMP EXPAND 54,365 vs gel 51,442, borne propre +0,270 pp, 87 réparations/61 dommages (classe0 22R36D ; classe1 65R25D) ; borne vs LAST −5,531 et vs COUNT8 −1,999. MID-AMP EXPAND 52,984 vs gel 50,023, borne +0,479 propre, 96R90D (classe0 92R2D, classe1 4R88D). ROLL180 MID 54,077, borne propre −0,028 ; délai 54,203, borne −0,021. SIGNED-AMP DELAY7 nominal 57,423 %, mais borne −1,691 LAST, −2,074 propre gel 57,022 %. ROLL180 56,673 % : le contrôle retardé donne davantage, aucun bénéfice démontré des six labels récents. Aucun bras actif récent ne bat simultanément gel propre, LAST et COUNT8 aux bornes.

## Transport et contrôles

22/126 actualisations ont une borne positive face à leur gel propre. Une seule sur 126 a les deux bornes positives LAST et COUNT8 : END-AMP EXPAND 2019, BA 55,841 %, +0,202/+1,594, mais −2,600 pp face à son gel. 0/126 positif face aux trois références, 0/168 BA ≥60 %. Le retour du vrai label permet de modifier la règle causale, ne garantit pas de choisir le bon signe. Aucune conclusion de gain stable ; ne pas ajuster les fenêtres après observation.

19 683 fixtures, contre-exemple de magnitude à rang identique, 116 préfixes des caractéristiques, 120 coupes de routes avec perturbation des labels courant/futurs (aucun changement de décision/soutien jusqu'à la coupure). Un t+1 n'entre qu'après révélation, jamais dans la décision correspondante. Réduction à l'histogramme incrémental exact. Deux exécutions V8 identiques, 27.217 s et 26.916 s, FNV des agrégats `8d26af7014977f3a`. 3 653 jours 2012–21, FNV entrée 8bc16902c74ab2e0, aucune réserve 2022–26. Aucun prix, vecteur individuel, ordre ou résultat financier publié.
