# GRAM — Une fenêtre courte peut garder une longue mémoire

**Résultat synthétique :** à fenêtre 1, la correction au repère fixe oublie la différence initiale dès la première vérité commune. La correction par rapport à sa propre prévision reste différente sur **12 prévisions sur 12**. En continu, l’écart décroît de 1/2 à −1/4096 en alternant de signe ; avec le décodeur binaire, deux états atteignables maintiennent une différence entière qui alterne de signe.

| Mise à jour | Prévisions différentes sur 12 | Après la dernière vérité |
|---|---:|---|
| Résidu contre repère fixe | 1 | États égaux |
| Résidu contre propre prévision, rationnel | 12 | États différents |
| Binaire, amorce avec prévision commune nulle | 0 | Coalescence immédiate |
| Binaire, autre amorce atteignable (prévision commune 1) | 12 | États opposés |

Avec repère fixe, la fenêtre après W mises à jour ne contient que les W couples repère/réponse communs ; **46 suffixes binaires** vérifiés pour W=1,2,3,5. Avec une propre prévision linéaire et W=1, une différence de prévision δ donne une différence de résidu −δ et donc un prochain écart −δ/2. Le mécanisme est causal : c’est de la dépendance à l’amorce, pas une fuite d’information. La seconde amorce binaire est atteignable quand le dernier résidu est 0 (la politique prévoit 1) et que la vérité suivante diffère.

Conséquence pour TRAME : pour mesurer l’effet d’un historique plus long, comparer sur un état dont l’oubli est garanti (résidus CUT/TWIN fixes), ou documenter explicitement l’état transmis et les traces résiduelles. Une égalité après expiration n’est pas obligatoire pour des prévisions récursives. Aucun résultat de marché, réserve inchangée.

Rejouer : `python check.py` (bibliothèque standard, fractions exactes). [Protocole](PROTOCOL.md) · [Sortie](results.json).
