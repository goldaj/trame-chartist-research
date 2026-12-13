# H+1 · Répéter une courbure arrondie pendant 24 heures donne un faux espoir de couverture

Sur **8 760 heures de 2021**, CUT donne **53,807 %**. Les **54 oppositions naïves** de courbure réelle/nominale autour du 10 ans exposent **26 erreurs** à la première heure simulée, plafond **54,103 %**. Étendre l’activation aux 24 premières heures couvre **1 296 heures** mais toujours **54 observations** ; avec 593 erreurs à réparer parfaitement au besoin, le plafond naïf passe à **60,577 %**. Ce n'est pas un modèle ni une preuve que le phénomène dure 24 heures.

Avec la garde conditionnelle d'arrondi, seules **deux courbures** restent certaines. Même répétées jusqu'à 24 heures, elles ne couvrent que **20 erreurs** et plafonnent à **54,036 %**. L'opposition du simple déplacement du 10 ans touche **337 erreurs** sur **31 observations** dans la fenêtre de 24 heures (plafond **57,660 %**). Ne pas choisir la fenêtre ou omettre l'incertitude d'arrondi d'après un seuil atteint par un oracle.

Dates communes réelles/nominales, empreintes et 228 observations reproduites. La disponibilité reste une simulation du lendemain à 06 UTC ; aucune réception historique n'est établie. Aucun décodeur ajusté, aucun prix ou décision individuelle publié, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
