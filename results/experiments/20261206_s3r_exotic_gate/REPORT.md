# Cycle 40 · GATE : les rangs se lisent-ils différemment selon la volatilité ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/12ad428e6e4af3d1fa48ae6a6a61bb15e5d4686e/research/s3r_exotic/PROTOCOL_40_GATE.md). Cinq plis annuels 2017–21, 43 800 origines BTC/USD Bitstamp H1 ; embargo de 20 h. Le régime est un rapport de variation entre les 6 heures finales et les 48 précédentes. Les témoins conservent les mêmes variables de régime, mais lisent les rangs sans interaction, les lisent avec un régime retardé de 24 h, ou dupliquent les rangs.

| Année | Ancre | PIVOT | Sans interaction | GATE courant | GATE retardé | Rang répété |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,69 % | 53,66 % | 53,64 % | 53,34 % |
| 2018 | 56,66 % | 57,23 % | 57,17 % | 57,17 % | 57,07 % | 57,12 % |
| 2019 | 55,60 % | 57,19 % | 57,36 % | 57,43 % | 57,48 % | 57,50 % |
| 2020 | 56,00 % | 56,58 % | 56,69 % | 56,63 % | 56,60 % | 56,81 % |
| 2021 | 53,63 % | 53,55 % | 53,53 % | 53,50 % | 53,60 % | 53,32 % |
| Regroupé | 55,01 % | 55,54 % | 55,63 % | 55,63 % | 55,62 % | 55,57 % |

**Interaction non établie.** À 55,6266 %, GATE ne fait pas mieux que les mêmes champs sans interaction (55,6313 % ; IC95 apparié de l'écart [−0,056 ; +0,049] pp). Ni les scores ni le Brier n'isolent le régime courant comme cause. Toutes les bornes corrigées sont négatives et GATE ne bat le retard que trois années sur cinq. Le score ponctuel supérieur à PIVOT motive au mieux une comparaison de quels champs de régime servent, pas la promotion d'un décodeur conditionnel. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : régime constant, réponse à un choc sans modifier le régime retardé, échelle, données manquantes, futur non vu, ancre et PIVOT identiques à SPLICE, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.gate --out exotic40`. [Provenance et métriques](metrics.json), aucune réserve ouverte ni donnée par cas publiée.

**Suite :** examiner si un décodeur local dans le temps peut réduire l'écart entre années, avec pondération causale de l'historique, régime figé et aucun changement des origines scorées.
