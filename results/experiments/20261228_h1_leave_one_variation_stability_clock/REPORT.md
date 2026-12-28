# H+1 — horloge de stabilité au retrait d'une variation

Protocole [gelé avant calcul](https://github.com/goldaj/trame-chartist-research/blob/b468073549fddab197f7bb32b42d0eee1e006d23/results/experiments/20261228_h1_leave_one_variation_stability_clock/PROTOCOL.md), deux exécutions identiques octet pour octet, SHA-256 métriques `edd568dae7aba099d71e989c9c4f6901418981619153ff9269a199e131c5856b`. 15 625 fixtures exhaustives de longueur 6, 3 340 distinctes entre TRANSITION et UNIT ; parité préfixe, échelle ×3, suppression et horaires retardés. 16 fichiers natifs vérifiés, 8 739 TRAIN 2018, deux fenêtres DEV séparées de 1 443 heures chacune, coupures réinitialisées, cible suivante sans réétiquetage. 20 ajustements/évaluations (10 bras × 2 fenêtres), pas 20 nouvelles grammaires. Aucun accès à 2022–26.

## Identité structurelle

Pour N>0 la robustesse équivaut à N>max(w). Supposons N positif et stable en signe après ajout de x. Si la robustesse apparaît alors N≤max(w) et N+x>max(w,x), donc x>0. Si elle disparaît, N>max(w) et N+x≤max(max(w),x) ; pour x≥0 les deux inégalités N+x>max(w) et N+x>x seraient vraies, contradiction. Donc x<0. Pour N<0 appliquer aux opposés. Le déclencheur n'est jamais un nouveau signe hors du dernier mouvement ; la durée et les magnitudes peuvent toutefois varier. Tests exacts sur toutes les transitions, pas de prétention qu'un signe détermine à lui seul ces frontières.

| Bras | Août–sept BA % | Borne Δ LAST pp | R/H | Nov–déc BA % | Borne Δ LAST pp | R/H |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 55,099 | 0,000 | 0/0 | 56,902 | 0,000 | 0/0 |
| LENGTH | 55,099 | 0,000 | 0/0 | 56,902 | 0,000 | 0/0 |
| OPEN | 55,099 | 0,000 | 0/0 | 56,902 | 0,000 | 0/0 |
| TRANSITION | 55,130 | -0,929 | 51/50 | 56,186 | -1,787 | 48/58 |
| REVERSE | 54,935 | -1,155 | 44/45 | 56,474 | -1,446 | 46/52 |
| UNIT | 55,500 | -0,356 | 26/20 | 57,036 | -0,420 | 19/17 |
| LEVEL | 54,241 | -1,776 | 39/50 | 55,824 | -2,243 | 39/54 |
| FIX4 | 55,099 | 0,000 | 0/0 | 56,902 | 0,000 | 0/0 |
| CLOCK-LAG | 53,829 | -2,157 | 45/63 | 55,133 | -3,070 | 56/81 |
| TOKEN-LAG | 54,918 | -0,870 | 25/28 | 56,328 | -1,769 | 29/37 |

TRANSITION diffère en code de UNIT sur 1 320/1 292 origines, de LEVEL sur 990/859 ; CLOCK-LAG sur 960/1 006. Mais TRANSITION ne répare qu'une erreur nette (+51−50) avant de perdre dix réponses (+48−58). UNIT bat CLOCK-LAG avec bornes descriptives +0,482 et +0,687 pp, **sans battre LAST avec borne positive** ; donc aucune valeur incrémentale établie, encore moins la version amplitude. LENGTH, OPEN et FIX4 reproduisent LAST. Le signal local n'est pas le CUT apparié, CUT 55,308 % sur d'autres dates. Pas de nouveau seuil, pas de promotion. Réserve fermée, aucun poids/prix/prédiction individuel publié.

Rejouer `python run.py <2018H1> <2018Q3> <2018Q4> <2019>` avec les 16 fichiers natifs épinglés dans le programme, sans nouvel accès réseau ; voir [metrics.json](metrics.json).