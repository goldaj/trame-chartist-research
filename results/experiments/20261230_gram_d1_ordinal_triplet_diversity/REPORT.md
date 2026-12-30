# GRAM D1 · Diversité et retour des triplets ordinaux

**Résultat négatif.** La richesse des motifs ordinaux de longueur trois et le retour du dernier motif ne capturent pas de signal robuste. Les changements de motifs reproduisent presque LAST dans la fenêtre récente ; il ne s'agit pas d'une amélioration de LAST.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent visibilité](../20261230_gram_d1_return_visibility_graph/REPORT.md). Préenregistrement `427bf2dd73c12bd045ca01ea53ca42a25e960792`, code retrouvé à l'identique avant calcul. 12/12 BA témoins parent exactes. 6 561 mots synthétiques, diversité sensible à ABS sur 3 640, à rotation sur 1 240 ; fréquence du dernier motif sensible au retournement sur 2 360. Diversité, changements et collisions invariants sous retournement global et réflexion des valeurs (bijection des motifs), ne pas les compter comme nouveaux témoins indépendants. 116 préfixes, deux exécutions V8 identiques 9903/9955 ms, FNV64 agrégats `c819b34a476c4c4a`. 60 nouveaux scores dont témoins, 72 évaluations/rejeux.

| Bras 2020–21 | BA % | Borne gain LAST pt | Borne gain COUNT pt | Double appui /731 | Plafond double appui % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| ORD-DIVERSE | 50,564 | -10,007 | -5,192 | 728 | 57,362 |
| SIGN-DIVERSE | 51,862 | -10,514 | -4,868 | 693 | 57,362 |
| ABS-DIVERSE | 49,655 | -11,394 | -7,207 | 730 | 57,362 |
| ORD-ROT | 49,609 | -11,916 | -7,468 | 730 | 57,362 |
| ORD-LAG7 | 53,010 | -6,855 | -3,708 | 728 | 57,362 |
| LAST-REPEAT | 49,683 | -11,487 | -6,806 | 726 | 57,377 |
| REPEAT-ROT | 48,399 | -13,717 | -8,301 | 725 | 57,362 |
| REPEAT-LAG7 | 54,775 | -6,380 | -2,986 | 726 | 57,653 |
| ORD-CHANGE | 57,334 | -0,926 | 1,208 | 718 | 57,362 |
| ORD-COLLISION | 54,027 | -6,575 | -2,677 | 681 | 57,362 |

- ORD-DIVERSE 50,564 %, 107 réparations classe0/182 dommages classe1, borne −10,007 pt contre LAST57,362 %. Dégrader l'amplitude en signe ne répare pas le problème (51,862 %). La rotation change 256/731 codes ; la diversité décalée de sept jours 53,010 % fait mieux nominalement, mais ne bat pas les références.
- ORD-CHANGE 57,334 %, 5R/6D seulement vs LAST (borne −0,926 pt), +1,208 pt de borne versus COUNT8 dont la BA est plus faible. 378/731 codes distincts de diversité ; plafond soutenu exactement LAST. Le signal est une quasi-répétition de la décision, pas une amélioration généralisable. Les trois égalités exactes LAST d'ORD-CHANGE dans les fenêtres anciennes sont empiriques, non assertion d'identité universelle.
- Le plafond soutenu le plus haut du lot, 57,653 %, est celui du témoin REPEAT-LAG7 récent, score réel54,775 %. 10/60 bornes positives LAST, 2/60 COUNT, aucune simultanément. 0/60 scores≥60 %. Aucun candidat promu : ne pas retuner les catégories ni ouvrir la réserve.
