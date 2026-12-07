# H1-222 RELEASECLOCK

**55,737 %** avec la publication d'une version Bitcoin Core comme variable de contexte, contre **55,714 %** pour CUT ; +0,023 point, IC95 % apparié mensuel [−0,005 ; +0,052] et borne unilatérale simultanée −0,007 point. Les témoins retardés de sept et quatorze jours donnent 55,707 % et 55,714 % ; quatre années favorables sur cinq pour chaque comparaison, mais aucune ne passe la borne requise. 42 décisions changent sur 43 800 (0,095 % de masse équilibrée), Brier 0,2456420 pour les deux. **Aucun gain établi.**

Sur les 1 584 heures ajustables, 56,23 % contre 55,60 % (sous-groupe descriptif, non cible). Les 25 publications horodatées sur [GitHub](https://docs.github.com/en/rest/releases/releases#list-releases) couvrent 1 728 origines (3,95 % de masse équilibrée) ; même une correction parfaite de chaque heure de ce support, sans changer les autres, ne pourrait relever 55,714 % à 60 % sur cette cohorte. L'horloge est celle de cette plateforme, pas la première annonce : le [billet officiel pour 0.21.0](https://bitcoincore.org/en/2021/01/14/release-0.21.0/) est daté du 14 janvier, tandis que GitHub indique le 15 UTC. Un décalage d'une heure est appliqué après l'horodatage GitHub, non une marge avant publication. Pas de supposition sur le contenu des versions.

Deux exécutions, métriques et archive privée identiques ; fixtures disponibilité, expiration, édition future, trous, isolation des labels. Réserves 2022–26 intactes. [Métadonnées publiques compactes et épinglées](bitcoin-core-publications-2017-2021.json) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_222_RELEASECLOCK.md) · [Code](/research/s3r_exotic/releaseclock_h1_222.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.releaseclock_h1_222 --private results/experiments/20261207_s3r_exotic_releaseclock/bitcoin-core-publications-2017-2021.json --out exotic222
```
