# VALID · Un seul changement de place suffit pour tous les tokens ajoutés par le mélange

Relecture sans labels des **8 709** fenêtres H+1 2021 [du pilote à deux places](../20261214_h1_coherent_venue_return_tokens/REPORT.md). Les **75** résultats nouveaux du mélange se trouvent dans **75** fenêtres, tous accessibles en **un seul** changement de place avant la fermeture. Pas de nouveau résultat qui exige deux changements ou plus. Parmi eux : **34** premiers retours plus tôt que l'origine de prévision, **21** au dernier pas, **20** absences.

**349** fenêtres ont au moins deux pas de symboles discordants ; 75 y changent l'ensemble possible (21,49 %). Avec zéro ou un pas discordant (6 662 et 1 698 fenêtres), les chemins synthétiques ne peuvent que reproduire l'un des deux vrais mots. Ce filtrage est exact, pas une approximation de couverture. Le coût dynamique et le balayage des seize chemins concordent à chaque fenêtre.

La fragmentation arbitraire n'est pas nécessaire pour produire ce risque sur ce lot : une seule substitution de source, après un trou d'une place par exemple, peut modifier la frontière. Le test ne prouve pas qu'un tel trou ou une substitution a eu lieu. Ancrages propres, archives contrôlées et réserve intacte ; aucun prix, label ni score. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
