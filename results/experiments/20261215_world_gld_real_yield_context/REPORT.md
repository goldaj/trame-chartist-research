# Les taux réels américains ne stabilisent pas la prévision quotidienne GLD

1 005 séances de fit, 753 puis 504 séances de test communes à tous les bras. Les dates des [taux réels du Trésor américain](https://home.treasury.gov/interest-rates-data-csv-archive/) précèdent strictement celles des origines de clôture GLD ; l’heure de diffusion effective n’est pas observée.

| Bras | 2016–18 BA | 2019–20 BA |
|---|---:|---:|
| GLD seul | 50,782 % | 48,412 % |
| Taux réel 10 ans, niveau | 50,769 % | 47,714 % |
| Niveau et variations 10 ans | 51,707 % | 45,748 % |
| Enrichi pente/variations de courbe | 49,695 % | 47,265 % |
| Courbe retardée d’une observation de plus | 50,856 % | 48,512 % |

Le bras niveau et variations gagne +0,925 point sur le premier lot (46 réparations / 42 dégâts ; borne basse −1,347 point) puis perd −2,664 points. Ne pas confondre relation économique générale entre or et taux réels, et capacité vérifiée de prédire une séance. Pas de nouvelle réserve, aucun prix GLD redistribué. Script : JSON local de date/clôture GLD puis CSV du Trésor 2011–2020.
