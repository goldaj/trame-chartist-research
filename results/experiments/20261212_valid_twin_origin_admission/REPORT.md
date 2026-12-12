# TWIN : la vérification à l’origine passe sur les cinq plis

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Rejeu **1 826 origines** à partir de 21 jours UTC closes au point prévu. Les cinq plis 2017–21 (365/365/365/366/365) donnent tous les mêmes décisions que leur calcul en lot, avec un écart de probabilité ≤ **3,34×10⁻¹⁶**. Rien ne change au repère. Le contrôle [précédent](../20261212_valid_twin_reference_replay/REPORT.md) vérifiait la parité unitaire pour 2021 uniquement.

L’entrée contrôlée refuse les huit fixtures : dernière date trop vieille ou future, doublon, arrivée après la limite ou avant clôture, prix invalide, volume négatif et dimensions incorrectes. Elle n’utilise aucun prix du lendemain pour produire le score. **L’heure de réception était simulée** dans les 1 826 rejeux : ce n’est ni la qualification d’un flux réel ni le lancement d’une collecte prospective. Le flux réel, sa marge et les décisions de repli restent à prévoir.

Copier le [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) en `twin_input.py` à côté du présent script ; même historique et même commande un fil CPU. Aucun renseignement par cas, prix, poids, ordre ou accès à la réserve.
