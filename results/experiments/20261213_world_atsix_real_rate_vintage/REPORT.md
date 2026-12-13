# WORLD · ATSIX : un taux réel d’enquête avec garde de millésime

Revue documentaire de [l’ATSIX](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/atsix) et de sa [note technique](https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/atsix/ATSIX-Technical-Document.pdf). Ce modèle utilise les prévisions SPF et Blue Chip pour estimer l’inflation attendue de 3 à 120 mois. Le taux réel ex ante officiel est la moyenne des taux nominaux sur les quinze premiers **jours calendaires** du mois moins l'inflation d'enquête de même échéance ; le résultat conserve une prime de risque d'inflation. Il est donc différent du rendement TIPS **et** non indépendant de SPF.

| Version de l’information | Décision |
|---|---|
| Ligne jusqu’à juillet 2016 inclus | Paramètres estimés en juillet 2016 ; ne pas lire ces lignes comme prévisions disponibles plus tôt. |
| Août 2016 et plus tard | Facteurs filtrés et mise à jour en temps réel selon la note ; vérifier la première date de publication effective pour chaque point, le site n’indiquant qu’une cadence autour du 20. |
| Changements de modèle | Réestimation historique signalée en 2016 (la page date la modification du 21 octobre), autre recalibrage le 29 août 2019, généralement sans révision d'après la note sauf exception documentée. Ne pas déduire d'un seul XLSX actuel que toutes les lignes sont identiques aux éditions servies à l'époque. |

La période août 2016–décembre 2021 a **au plus 65 mois calendaires** candidats, ni 65 vintages qualifiés, ni des milliers de signaux horaires. Le test utile : isoler le niveau 120 mois, la pente 60→120 mois et l’inflation 5 ans dans 5 ans (via la formule des facteurs, pas la simple différence des niveaux). Comparer au TIPS à même maturité, à la moyenne nominale de mêmes dates, et au témoin SPF seul pour mesurer un apport supplémentaire plutôt que compter deux fois la même enquête. Horodatage indépendant du mois observé, contrôle retardé, jours et éditions distincts ; rien n'autorise à employer ce facteur avant parution.

Prochain jalon : repérer trois éditions d'époque (avant/après reparamétrage 2019) et tester la stabilité des valeurs à même mois vs fichier courant, en n'extrayant que des données pré-2022. Aucune valeur financière consultée, de fichier de marché téléchargé, de nouveau fit ni de réserve ouverte dans ce cycle.
