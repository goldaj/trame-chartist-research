# Cycle 30 · SPINE : combien de champs portent le signal de RIFT ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/0a877963d8c404fc63b932f992ecfcd834646806/research/s3r_exotic/PROTOCOL_30_SPINE.md). 43 800 origines BTC/USD Bitstamp H1 et cinq plis rétrospectifs 2017–21 ; même cible, Ridge, seuil TRAIN et embargo de 20 h. Les champs et leurs onze sous-ensembles sont déclarés d'avance. Les dimensions ci-dessous excluent les huit champs communs et le masque M1. Les deux colonnes de bornes sont les bornes inférieures unilatérales corrigées de Bonferroni pour 22 comparaisons, en points de pourcentage.

| Variante | Champs | Précision équilibrée | Années > ancre | Borne vs ancre | Borne vs RIFT |
|---|---:|---:|---:|---:|---:|
| rank | 3 | 55,52 % | 5/5 | 0,069 | −0,274 |
| shape | 6 | 55,43 % | 5/5 | −0,009 | −0,357 |
| w5_10 | 8 | 55,31 % | 5/5 | −0,122 | −0,524 |
| w20 | 4 | 55,27 % | 4/5 | −0,060 | −0,702 |
| w10_20 | 8 | 55,17 % | 3/5 | −0,187 | −0,733 |
| active_return | 3 | 55,17 % | 5/5 | −0,196 | −0,674 |
| w5 | 4 | 55,16 % | 3/5 | −0,287 | −0,682 |
| move | 6 | 55,13 % | 5/5 | −0,245 | −0,722 |
| w10 | 4 | 55,06 % | 2/5 | −0,321 | −0,904 |
| contrast | 3 | 55,04 % | 2/5 | −0,325 | −0,869 |
| flip | 3 | 54,93 % | 1/5 | −0,402 | −1,034 |

**Piste, pas équivalence.** Les trois rangs de clôture des segments actifs donnent **55,52 %**, contre **55,50 %** pour les douze champs et **55,01 %** pour l'ancre. Les rangs battent l'ancre cinq années sur cinq (+0,51 pp ; IC95 descriptif [+0,21 ; +0,80] et borne corrigée +0,069 pp). L'écart ponctuel face à RIFT est de +0,02 pp (IC95 descriptif [−0,18 ; +0,20]). La borne corrigée (−0,274 pp) ne dépasse pas la marge de −0,20 pp préenregistrée : aucune compression ne passe le test. Le primaire MOVE (55,13 %) est derrière SHAPE (55,43 %) et derrière RIFT (IC95 de l'écart [−0,63 ; −0,12] pp). Ni victoire de la version compacte sur RIFT, ni preuve indépendante, ni 60 % atteint.

Fixtures pour l'extraction des canaux et le masque, intervention future, bras de contrôle identiques à CHORD ; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.spine --out exotic30`. [Métriques et provenance](metrics.json) ; aucune donnée par cas publiée, aucune réserve ouverte.

**Suite :** garder les trois rangs fixes et tester le rôle du choix du segment actif face aux segments calme, récent et ancien, ainsi qu'à un rang du même budget sans découpage par activité. Ne pas traiter les mêmes cinq plis comme preuve de confirmation.
