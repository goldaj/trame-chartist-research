# Protocole · ablation moyenne/variance des masses annulées

Le pilote [dispersion J1](../../../results/experiments/20261231_d1_cancel_age_dispersion/REPORT.md) a montré que ni le second moment ni son écart FIFO/LIFO n'améliorent conjointement LAST et COUNT8. Il publie la comparaison des deux disciplines, mais la question variance versus moyenne des mêmes appariements n'a pas encore de borne appariée directe. Préenregistrer un diagnostic et non une retouche.

- Même code, données bornées, splits et graines que le pilote : FNV-1a 8bc16902c74ab2e0, aucune réserve, aucune nouvelle tête. Seuls agrégats publiés. Reproduire 48/48 BA à l'identique.
- 12 comparaisons appariées (6 fenêtres ×2 disciplines) VAR vs MEAN, mêmes origines et décisions fixes, réparations/dommages par classe et borne bootstrap circulaire 30 jours (1000, mêmes graines). Support TRAIN commun, oracle d'union des deux décisions purement rétrospectif. L'oracle corrige tout désaccord, ne constitue pas un sélecteur causal.
- Critère : distinguer variation d'information et performance de décision ; aucune promotion. Pas de nouvel ajustement ; compter diagnostic séparément. Deux exécutions <60s, contrôle de parité du parent et préfixes.
