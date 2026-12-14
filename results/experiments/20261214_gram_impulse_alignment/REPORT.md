# GRAM · Les files d’impulsions retiennent l’ordre, mais leur seuil ne permet pas de reprise

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et exemples](metrics.json)

Sur 279 936 chemins synthétiques, le calendrier propose 139 968 frontières, le témoin après tri émet 81 792 fois et l’appariement dans l’ordre réel 49 248 fois. L’ordre seul empêche **32 544** émissions ; aucune émission stricte n’est seulement retardée après celle du tri. La symétrie des signes et la stabilité de l’émission sous prolongement passent.

**Deux limites exactes expliquent le résultat.** Le coût dans l’ordre n’évolue qu’en ajoutant des écarts absolus entre rangs déjà assignés : après une occasion refusée, ajouter des paires ne peut pas rendre le même segment admissible. Et un budget entier ≤1 ne laisse au plus qu’un écart d’amplitude égal à 1. La polarité se déduit donc entièrement du signe net et de la position de ce seul écart : signe inversé s’il est au premier rang (17 280 cas), signe inchangé au dernier (17 280), zéro au milieu (1 728) ou sans écart (12 960). Le témoin trié peut produire le signe opposé au front strict dans 16 512 cas, mais cette opposition ne prouve pas une interaction entre plusieurs paires.

Verdict : ne pas tester cette version comme grammaire de réaccélération. Une variante future pourrait redémarrer explicitement à une frontière, ou comparer le taux d’écart par paire ; elle devrait être enregistrée à part et distinguer la reprise réelle du simple effet de dénominateur. Pas de donnée de marché ni de score BTC.
