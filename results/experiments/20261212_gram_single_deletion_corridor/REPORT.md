# Tolérer un point retarde ou supprime la première rupture

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). La règle garde l’ensemble exact des pentes compatibles après retrait d’au plus un point, jamais de l’ancre. Sur **52 488 préfixes**, la mise à jour en ligne égale l’énumération explicite des suppressions. Le test porte sur la première rupture et non sur la réinitialisation des segments suivants.

- Excursion isolée au pas 3 : le corridor classique s’arrête ; le corridor tolérant passe les huit pas.
- Changement persistant : l’arrêt se décale du pas 4 au pas 5.
- Sur **6 561 chemins**, **3 344** s’arrêtent avec la règle stricte, **1 270** avec la règle tolérante. Les **2 074** autres ruptures strictes sont encore ouvertes au dernier pas. Quand les deux ferment, 950 décalages valent un pas, 182 deux, 96 trois et 42 quatre.

Le compromis est réel dans les scénarios : moins de déclenchements isolés, mais moins de fraîcheur pour un changement durable. Ne pas traiter une incohérence géométrique comme la preuve d’une panne ni relancer le [corridor horaire négatif](../20261212_h1_slope_corridor_overlay/REPORT.md) avec une nouvelle tolérance après coup. Application possible à un contrôle de cohérence entre sources avant une campagne distincte. `node check.mjs`, aucun prix historique, ajustement ou réserve.
