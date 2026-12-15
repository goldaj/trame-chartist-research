# VALID · Préserver le chevauchement rend le placebo plus juste, sans faire apparaître de gain

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Le [placebo précédent](../20261215_valid_d1_edit_oracle_union/REPORT.md) tirait les quatre bras séparément, ce qui ne conserve pas leur redondance. Ce témoin permute **le paquet de quatre décisions** dans chaque strate (mois, signe TWIN, éligibilité précoce). Chaque tirage conserve simultanément le nombre de bascules par bras, la taille et la composition des recouvrements.

| Lot | Gain oracle réel | Gain du placebo conjoint, médiane / espérance exacte | Placebos conjoints au moins aussi hauts | Placebos indépendants au moins aussi hauts |
|---|---:|---:|---:|---:|
| 2020, union 42 dates | +5,250 pt | +5,308 / +5,325 pt | 54,10 % | 98,73 % |
| 2021, union 48 dates | +4,911 pt | +5,449 / +5,345 pt | 72,27 % | 98,63 % |

**Verdict corrigé :** par rapport à des bras artificiellement plus indépendants, les motifs étaient presque toujours battus ; à **diversité réelle constante**, ils restent ordinaires, mais pas presque toujours battus. Le premier témoin mesure l’effet conjoint de redondance et de localisation ; le second teste surtout la localisation des jours réparables. Aucun des deux ne constitue un routeur. Le plafond rétrospectif reste 61,946 % puis 60,750 %, et aucun 60 % n’est confirmé. Réutiliser les deux nulles pour les futurs menus, en préspécifiant les strates et leur traitement temporel.

Garde UTC exécuté. Une erreur de syntaxe locale a été corrigée avant exécution du test. Aucun cas, résultat prospectif ou accès réservé. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`.
