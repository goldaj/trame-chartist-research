# SHOCKLEASE : tirer des mots entiers plutôt que moyenner les témoins

Le [contrôle à intensité égale](../20261213_d1_shocklease_matched_rotation/REPORT.md) a montré +0,246 point contre TWIN, non établi. Il moyennait les descripteurs des rotations possibles : ici, chaque témoin utilise une rotation entière déterminée sans la cible, et son propre entraînement. Les **942 origines éligibles et 839 ajustées** sont identiques, sans changer horloge, seuil ou masques ; 384 éligibles ont plusieurs rotations admissibles. L'essentiel de la variance additionnelle des descripteurs touche les durées des fermetures et l'âge des attentes, mais les quatre totaux restent tous égaux.

| Lecture | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | .247736 |
| Ordre réel | 54,766 % | .247708 |
| Vecteur témoin moyen | 54,487 % | .247639 |
| 32 témoins entiers : médiane | 54,317 % | .247679 |
| 32 témoins entiers : étendue | 53,521–54,800 % | .247488–.247877 |

**2 témoins sur 32 égalent ou dépassent l'ordre réel**. Le résultat réel surpasse donc la plupart des témoins, mais pas tous, et ne bat pas TWIN avec un intervalle apparié tranché. Il reste descriptif : la distribution des rotations n'est pas le marché, les scores se recouvrent tous sur les mêmes dates, et l'échantillon de témoins ne forme pas un test de confirmation indépendant. Le témoin moyen n'est pas le seul à obtenir une calibration compétitive ; la médiane des témoins entiers garde un Brier plus bas que l'ordre réel. Ne pas modifier le choix des chocs, le masque ou le seuil sur la base de cette comparaison.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [agrégats et SHA](./metrics.json). Contrôle UTC et référence rejoués, aucun score individuel ni donnée 2022–26.
