# H+1 : récence relative des transitions

[Protocole](PROTOCOL.md) préenregistré 9416fb0bcfe26dc271489ee4552ac34650e240e6, 12 archives 2018 vérifiées par SHA, 4 326 TRAIN, 2 208 origines par trimestre, 12 évaluations ; 65 536 fixtures binaires et symétrie par complément validées. Aucun accès aux données 2019 ni à la réserve.

| Bras | Q3 BA | Q4 BA |
|---|---:|---:|
| LAST | 55.786 % | 56.794 % |
| STAY-AGE | 55.786 % | 56.753 % |
| FLIP-AGE | 55.786 % | 56.794 % |
| JOINT-AGE | 55.786 % | 56.753 % |
| COUNT | 55.786 % | 56.794 % |
| LAG-AGE | 55.786 % | 56.843 % |

**Résultat structurel : le sens du changement le plus récent est déterminé par le dernier signe.** Si un changement existe dans la fenêtre, la dernière transition 01 ou 10 aboutit au dernier bit, puisque les bits ultérieurs restent identiques. Donc FLIP-AGE n'ajoute qu'un indicateur d'absence de changement, et JOINT-AGE est largement redondant avec STAY-AGE. Les 65 536 mots répartissent les 9 couples de récence en matrice [[10922,1,21844],[1,0,1],[21844,1,10922]] ; seuls deux mots ont égalité sur les transitions de changement (les mots constants). Les égalités STAY sont les deux alternances strictes. Le couple (égalité, égalité) est impossible.

Q3 : 0 changement de décision pour tous les bras face à LAST. Q4 : STAY et JOINT 1 réparation, 2 dommages, -0,042 pp, borne -0,132. Seul LAG obtient +0,049 pp avec 2 réparations et 1 dommage, borne nulle. Aucune valeur prédictive nouvelle confirmée ; ces fenêtres font partie du corpus de découverte antérieur. CUT 55,308 % sur support distinct, pas de comparaison appariée. Ne pas retuner les catégories d'âge ; le prochain token devra apporter information non équivalente au dernier signe. [Code](run.py) · [Agrégats](metrics.json).
