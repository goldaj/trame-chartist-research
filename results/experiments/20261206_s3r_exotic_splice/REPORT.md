# Cycle 39 · SPLICE : un champ complémentaire ou un doublon ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d6d37fe7123ddf3fe1c2462a1249633e97e1a978/research/s3r_exotic/PROTOCOL_39_SPLICE.md). BTC/USD Bitstamp H1, 43 800 origines sur cinq plis 2017–21 ; embargo de 20 h. Un token à sept champs M1 unit les trois rangs PIVOT et les quatre écarts à la clôture SEAM. Les témoins à sept champs dupliquent l'une ou l'autre famille sans gain d'information et changent la pénalité effective de Ridge.

| Année | Ancre | PIVOT seul | SEAM seul | SPLICE | Rang répété | SEAM répété | Mélange 50/50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,44 % | 53,54 % | 53,26 % | 53,31 % | 53,50 % |
| 2018 | 56,66 % | 57,23 % | 57,26 % | 57,16 % | 57,23 % | 57,27 % | 57,27 % |
| 2019 | 55,60 % | 57,19 % | 56,20 % | 57,09 % | 57,44 % | 56,19 % | 56,95 % |
| 2020 | 56,00 % | 56,58 % | 56,20 % | 56,42 % | 56,80 % | 56,21 % | 56,34 % |
| 2021 | 53,63 % | 53,55 % | 53,77 % | 53,60 % | 53,30 % | 53,73 % | 53,47 % |
| Regroupé | 55,01 % | 55,54 % | 55,33 % | 55,51 % | 55,55 % | 55,29 % | 55,45 % |

**Complémentarité non établie.** Le vecteur complet devance le mélange de sorties de +0,06 pp, mais fait −0,04 pp vs PIVOT seul (IC95 apparié [−0,23 ; +0,16]), qu'il ne bat que deux années sur cinq. Même les rangs simplement recopiés obtiennent un score légèrement meilleur sans information nouvelle. Aucune conclusion de gain robuste, ni de 60 % atteint ou confirmé.

Contrôles : sept champs et masque, duplication exacte, neutralité d'un cas sans M1, intervention future, bras SEAM/PIVOT/ancre identiques à leur référence et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.splice --out exotic39`. [Provenance et métriques](metrics.json), aucune réserve ouverte ni donnée par cas publiée.

**Suite :** arrêter de concaténer systématiquement les champs. Tester si le décodeur doit interpréter différemment les mêmes rangs selon un régime causal de volatilité, avec témoins de même taille et couverture intégrale.
