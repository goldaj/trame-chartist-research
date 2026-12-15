# Écho ordinal : la récence apparaît même sans mémoire

En énumérant **331 776 cas** de mots stricts de quatre rangs indépendants, il y a **25,72 %** d’ex æquo parmi les donneurs à distance minimale. Si on départage toujours en faveur du plus récent, il est choisi **43,16 %** du temps ; en faveur du plus ancien, sa fréquence descend à **24,76 %**. Le partage à parts égales redonne 33,33 % à chaque donneur. Pas besoin d'un signal temporel pour cet excès de récence.

| Diagnostic descriptif | Témoin uniforme indépendant | Pilote H1 |
|---|---:|---:|
| Donneur le plus récent | 43,16 % | 43,12 % (7 555/17 520) |
| Meilleure distance nulle | 11,99 % | 11,95 % (2 093/17 520) |

Le taux exact de match vaut aussi 1−(23/24)³. Le parallèle ne constitue pas un test de marché : les fenêtres H1 se chevauchent et peuvent inclure des rangs égaux ; le témoin est uniforme et sans égalité interne. Il montre en revanche que ces seuls compteurs ne distinguent pas mémoire réelle et biais mécanique. Pour une prochaine version, comparer une agrégation des suites ex æquo à un témoin conditionné sur la distribution des mots TRAIN. Ni nouveau score de prévision, ni accès à la réserve. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs`.
