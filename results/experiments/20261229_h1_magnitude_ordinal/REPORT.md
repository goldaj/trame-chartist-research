# Grammaire d'amplitude relative et d'extrêmes H+1

**Résultat descriptif, non promu.** 20 évaluations, deux replays identiques, 16 SHA, 376 contrôles de préfixe, 4 323 TRAIN, 4 416 origines intermédiaires non utilisées, 1 443 + 1 443 origines DEV. Aucun raccord de trou ni utilisation de la réserve 2022–2026.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55.099 % | 56.902 % |
| COUNT8 | 55.381 % | 56.764 % |
| ABS-RANK | 55.099 % | 56.902 % |
| DOMINANT | 55.500 % | 57.610 % |
| BALANCE | 55.099 % | 56.902 % |
| TOP-TWO-SIGN | 55.099 % | 56.902 % |
| WEIGHTED | 54.709 % | 56.593 % |
| RUN-RANK | 55.099 % | 56.902 % |
| ABS-RANK-LAG | 55.099 % | 56.902 % |
| DOMINANT-LAG | 55.099 % | 56.902 % |

Six des huit nouveaux bras reproduisent exactement LAST dans les deux fenêtres. DOMINANT constitue une différence descriptive dans le même sens : 55,500 contre 55,099 (+0,401 pp, 56 réparations, 50 dommages, borne −0,732 pp), puis 57,610 contre56,902 (+0,708 pp, 62 réparations, 52 dommages, borne−0,377 pp). Les bornes face à COUNT8 sont −1,040 et −0,283 pp. L'amélioration ponctuelle n'atteint donc pas la règle de robustesse préenregistrée. DOMINANT-LAG, qui avait donné un gain local J1 en 2017, ne change ici aucune décision. WEIGHTED dégrade les deux fenêtres. La magnitude relative d'un mouvement dominant mérite un autre support temporel indépendant si admissible, mais n'est pas un modèle à promouvoir ; ni paramètres choisis après coup, ni réserve ouverte. BALANCE utilise ici le signe d'une somme rationnelle exacte (différence d'implémentation explicitée avant test), et le lissage garde la taille nominale de TOP-TWO-SIGN/RUN-RANK. [Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Métriques](metrics.json).
