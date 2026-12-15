# H1 · Contrastes à plusieurs échelles : les coefficients changent, la rotation ne change aucune décision

Sur **8 759 origines par année**, déplacer l’historique de six heures change les coefficients signés dans toutes les fenêtres, mais produit **zéro décision différente** du vrai ordre. Les probabilités changent de **0,000131** au maximum en 2020 et **0,000101** en 2021 (en unités 0–1) : pas d’identité numérique stricte, mais pas de test directionnel utile de l’orientation via ce témoin. Une hypothèse structurelle est que cette rotation réexprime largement les mêmes contrastes des huit paquets de trois heures, à normalisation près.

| BTC hausse H+1 | 2020 | 2021 |
| --- | ---: | ---: |
| CUT | 56,825 % | 53,813 % |
| Coefficients signés | 56,551 % | 53,291 % |
| Rotation de six heures | 56,551 % | 53,291 % |
| Coefficients absolus | 56,845 % | 53,708 % |
| Signe parent/enfant ajouté | 56,525 % | 53,224 % |

La relation parent/enfant modifie 66 et 64 décisions vis-à-vis du signe simple, mais ne relève pas le score. Son écart avec CUT est négatif sur les deux lots, IC95 hebdomadaire [−0,702 ; +0,066] puis [−0,975 ; −0,197] point. L’orientation absolue est un meilleur témoin que la rotation de six heures pour ce décodeur ; elle ne bat pas CUT de façon reproduite. Les fenêtres utilisent 24 clôtures exactes et aucun prix futur.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette graphe H1 épinglé>`. UTC vérifié, aucune réserve ni sortie individuelle.