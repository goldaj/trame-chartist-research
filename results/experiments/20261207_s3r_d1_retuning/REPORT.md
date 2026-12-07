# D1-110 · RETUNING

**54,68 %** avec la surprise des frais réseau à charge comparable, contre **54,52 %** pour TWIN, soit +0,16 point (IC apparié mensuel 95 % [−0,98 ; +1,29]). Une seule année devant TWIN. La charge correctement appariée bat le simple centrage des frais (+0,86 point, borne corrigée +0,07 point, 4/5 ans) mais pas le contrôle par rotation de façon robuste. Pas de nouveau modèle promu.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé | 54,52 % | 0,247736 |
| Surprise des frais à charge mesurée | 54,68 % | 0,247596 |
| Charge historique réappariée | 54,38 % | 0,247677 |
| Frais centrés sans charge | 53,82 % | 0,247705 |

110 décisions changent sur 1 826 (6,04 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Le changement s'applique à 1 461 origines où le TRAIN est suffisant, malgré la couverture complète de la source. Fenêtre réseau arrêtée trois jours avant l'origine de décision ; cette marge ne prouve pas la disponibilité historique réelle du snapshot. Fixtures séparant deux régimes malgré les mêmes frais, plateau, jours manquants et futur ; TWIN et replay bit à bit. Aucun score confirmatoire, aucune période réservée ouverte, aucune donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_110_RETUNING.md) · [Code](../../../research/s3r_d1/retuning.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.retuning --private network_sources --out daily110`. Reconstituer auparavant TWIN D1-38 et le cache BLOCKCLOCK.
