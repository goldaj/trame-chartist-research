# Cycle 29 · CHORD : écart au mouvement linéaire de clôture

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/e9aee59ff0ad3f208bd4ca8123a33b8078de1890/research/s3r_exotic/PROTOCOL_29_CHORD.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. On teste si conserver l'écart de chaque segment au trajet rectiligne est préférable au rendement signé non corrigé. Les deux tokens comparés ont les mêmes champs d'activité, la même normalisation relative et le même ordre. Le bras « mouvement net » retient un seul rapport signé.

| Année | Ancre + heure | RIFT trié | CHORD résiduel | Témoin non corrigé | Mouvement net |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,82 % | 53,53 % | 53,70 % | 53,51 % |
| 2018 | 56,66 % | 57,27 % | 56,59 % | 56,77 % | 56,92 % |
| 2019 | 55,60 % | 56,25 % | 55,68 % | 55,72 % | 55,71 % |
| 2020 | 56,00 % | 56,06 % | 55,90 % | 55,94 % | 55,87 % |
| 2021 | 53,63 % | 54,35 % | 53,55 % | 53,57 % | 53,51 % |
| Regroupé | 55,01 % | 55,50 % | 54,99 % | 55,08 % | 55,05 % |

**Résultat négatif.** La soustraction du mouvement linéaire fait moins bien que son témoin apparié sur cinq années sur cinq : −0,09 pp regroupé (IC mensuel apparié [−0,181 ; −0,00024] pp, la borne haute est pratiquement nulle). Contre l'ancre : −0,02 pp (IC [−0,10 ; +0,05]). Contre RIFT trié : −0,51 pp (IC [−0,87 ; −0,16]). Ce test écarte le remplacement brut par les seuls résidus, pas leur possible valeur en complément d'autres champs. Pas de nouvel échantillon de confirmation.

Fixtures : pente constante, symétrie du signe, changement d'échelle 3 000×, intervention sur le futur, parité exacte des bras inchangés face à RIDGELET. Deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.chord --out exotic29`. [Métriques, Brier et empreintes](metrics.json) ; sorties par cas hors Git.

**Suite :** retrouver la plus petite sous-grammaire RIFT qui conserve le signal rétrospectif, par ablation des trois échelles et séparation de signe/activité ; mêmes prédictions d'ancre et aucun changement de cible.
