# VALID · Six mouvements donnent un vrai contre-exemple à quatre

Avec quatre mouvements, les **8 inversions strictes** sur 1 120 préfixes sont toutes des fenêtres dont la première moitié temporelle est vide de mouvement. On compte en outre 196 neutralisations dans chaque sens. En transposant la même règle à six mouvements, **864 inversions strictes** demeurent sur 59 136 préfixes même lorsque les deux moitiés temporelles sont actives (888 avant ce filtre). Par exemple, avec [−1,0,0,0,−1,−1,−1,−1,+1], le contraste est −2 par activité et +2 au temps.

Pourquoi : les deux contrastes sont pairs et le décalage d'un mouvement fait varier leur différence d'au plus 2. Pour s’inverser ils doivent différer d’au moins 4. En s'arrêtant sur le quatrième mouvement, cela exige de n’avoir aucun mouvement en première moitié du temps. Avec six, la couture de temps peut être deux mouvements derrière celle d'activité tout en ayant croisé un mouvement. Cela justifie de comparer les deux signes sur un **masque à deux moitiés actives**, plutôt que compter les changements de couverture comme des progrès. Aucune conclusion marché.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
