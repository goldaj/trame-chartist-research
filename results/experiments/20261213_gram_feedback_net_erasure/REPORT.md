# GRAM · Double cycle net résistant à l’effacement d’un arc

La frontière existe sur cinq lettres, pas sur quatre : **0 des 729 graphes orientés à quatre sommets** la certifient, malgré 186 graphes cycliques. Sur les **78 125 mots équipondérés de sept lettres à cinq symboles**, **360** (0,4608 %) atteignent le certificat, tous à la septième lettre. Un premier cycle net ordinaire apparaît dans 39 000 mots (49,92 %). Ces fréquences synthétiques ne sont pas des taux de marché.

**Équivalence.** La suppression d'un arc rend le graphe acyclique exactement lorsque cet arc est présent dans chacun de ses cycles. Donc le certificat exige un cycle et l’intersection vide des arcs de tous les cycles. Deux cycles disjoints en arcs suffisent ; la fixture n’exige pas que toute intersection vide se réduise à cette paire. Rejeu par tri topologique indépendant sur tous les états visités.

**Témoin d’annulation.** `0,1,2,0,3,4,0` contient deux triangles partageant un sommet, pas d’arc. Ajouter `2` annule `2→0`, donc le certificat terminal retombe ; la première émission garde son heure de clôture. Un graphe qui garde tous les arcs observés n’a pas cette propriété. On efface ici un arc net tout entier, pas une exécution, ni le volume d’une bougie.

Aucun score BTC. Le support de cette fixture est faible : avant tout ajustement, chiffrer le support causal à cinq classes et le plafond des erreurs accessibles, avec le premier cycle net, le graphe non annulant et la durée seule au même masque. Ne pas faire d’emblée un fit, ni compter cette fixture comme grammaire validée sur marché.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). `python run.py`, un fil, bibliothèque standard, aucun accès aux prix ou à la réserve.
