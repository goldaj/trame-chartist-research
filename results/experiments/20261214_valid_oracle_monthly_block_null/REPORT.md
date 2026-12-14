# VALID · Préserver le rythme des votes reproduit aussi l’essentiel du plafond

Sur MONITOR 2019–21, blocs UTC complets : **34 mois / 24 840 heures**, **35 mois / 1 065 jours** ; référence conservée hors de ces mois. Les rotations conservent le nombre d’origines activables, l’heure et la quasi-totalité des transitions dans chaque mois. Par exemple H+1 **73,978 %** de transitions de signature réelles, **73,994 %** médian en rotation, **81,702 %** en mélangeant à même heure.

| Score oracle | H+1 | J+1 |
|---|---:|---:|
| Originaux, cohorte filtrée | **87,422 %** | **87,733 %** |
| Même rythme, signatures décalées | 86,975 % | 87,216 % |
| Mélange à même heure | 86,972 % | 87,186 % |

Le vrai supplément par rapport à la rotation est **0,447 point H+1 / 0,517 point J+1**. Le résultat rejoint le contrôle par direction et marge tout en conservant une autre propriété (l’ordre des signatures). Ce n’est pas un test de p-valeur sous stationnarité ni un backtest de stratégie : même les votes décalés vers le passé dans la rotation peuvent reboucler au sein du mois. La méthode ne sert qu’à construire un témoin rétrospectif. La première voix des placebos garde environ 50 %. `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON`. Réserve fermée.
