# VALID — 169 heures DVOL ne donnent que quatre dates quotidiennes appariées

Le gel décembre actuellement disponible permet **au plus 97 origines horaires et 4 quotidiennes** avec les deux fenêtres du pilote présentes (DVOL 24 h et témoin 48 h). Testées isolément, les fenêtres permettent chacune au plus 121 origines horaires et cinq quotidiennes, mais pas aux mêmes dates. La cohorte commune J+1 correspond aux origines du 20 au 23 décembre à 00 h UTC, sur seulement deux blocs calendaires. On n'a chargé ni spot, ni labels ni prévisions ; ceux-ci ne peuvent que réduire ce plafond.

Éviter de transformer cette semaine en validation directionnelle J+1 ou de retirer le témoin retardé pour gagner une date. À H+1 ce peut être un contrôle technique à paramètres gelés, pas une confirmation. Étendre d'abord le gel et conserver le même alignement, puis qualifier une source temporellement indépendante si nécessaire. Aucun score, aucune donnée 2022–2026.

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et bornes](results.json).
