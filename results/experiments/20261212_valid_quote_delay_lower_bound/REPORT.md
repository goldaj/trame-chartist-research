# VALID — Une marge de latence ne suffit que si elle borne vraiment les réceptions

**6 480** couples chemin–origine dans la fixture où chaque événement arrive au plus deux instants après son émission. On relit en ordre d’événement le préfixe retardé sélectionné à chaque origine.

| Marge supposée | Origines avec au moins une observation pas encore reçue | Suite de signes différente | Observations retenues (avec répétitions aux origines successives) |
|---|---:|---:|---:|
| Aucune | 4 320 | 1 872 | 18 144 |
| 1 instant | 1 728 | 648 | 12 960 |
| 2 instants (vraie borne de la fixture) | 0 | 0 | 7 776 |

Si émission (e), réception (r≤e+L) et origine (t), le préfixe (e+L<t) garantit (r<t) pour chaque observation. Donc les événements admis peuvent être rejoués dans un ordre stable, quelle que soit leur latence admissible. À la limite (r=t), on ne l’utilise pas. Cette règle échange de la fraîcheur contre une garantie sous hypothèse : le préfixe ne représente pas tout ce qui a pu être reçu. En l’absence de borne fournisseur crédible, 1, 5 ou 15 minutes fixes sont seulement des scénarios de sensibilité, pas une preuve d’absence de fuite. La fixture montre d’ailleurs l’échec d’une marge trop courte.

Pour l’archive de cotations en qualification : produire au moins la sémantique du timestamp, la fenêtre d’agrégation, et la preuve d’une borne ou une qualification explicite comme proxy. Rien ici n’établit une propriété de l’archive ni un score de prévision. [Protocole](PROTOCOL.md). Rejouer : `node check.js`.
