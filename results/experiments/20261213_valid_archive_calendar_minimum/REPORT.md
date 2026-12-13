# Budget de données : un trimestre complet ne suffit pas comme unique fenêtre d'intervention

On a mesuré séparément les 20 trimestres UTC et les cinq années de 2017–21, sans choisir une période ni entraîner de candidat. Une origine avant 2017 est hors des masques mais reste dans chacun des dénominateurs natifs. Le modèle imaginaire corrige toutes les erreurs des dates couvertes, sans dégrader aucune autre décision.

| Horizon | Repère global | Plafond sur un seul trimestre, min–max | Plafond sur une seule année, min–max | Masse d’erreurs annuelle à corriger pour 60 %, min–max |
|---|---:|---:|---:|---:|
| H+1 | 55,714 % | 57,757–58,099 % | 64,260–65,005 % | 46,1–50,2 % |
| J+1 | 54,521 % | 56,326–57,250 % | 63,132–64,259 % | 56,3–63,6 % |

**0 des 20 trimestres** suffit à l'un ou l'autre horizon, même en corrigeant tout. Une année complète rend 60 % possible sur le papier dans 5/5 cas à chaque horizon ; si la règle n'atteint au mieux que la moitié de la masse d'erreurs accessible sans dommage, **3/5** années passent à H+1 et **0/5** à J+1. Une vraie règle peut modifier des décisions correctes et dégrader ces plafonds.

Conséquence : un trimestre suffit pour vérifier provenance, horloges et mécanisme, mais son manque de couverture ne permet pas de trancher une stratégie applicable toute l’année. Pour une source qui ne déclenche des corrections que lorsqu'elle est présente, chercher une couverture pluri-régimes plus large ; ne pas choisir l'année ayant le plus d'erreurs, ni extrapoler ces chiffres à un score de marché réalisé. Tester ensuite la sélection d'erreurs précise, pas seulement la quantité.

Deux exécutions identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <CUT.npz> <TWIN.npz>`. Aucun accès à la réserve ni nouvelle règle promue.
