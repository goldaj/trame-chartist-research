# D1 — La dernière transition ne bat ni TWIN ni vraiment son témoin retardé

Même cible sur **731 jours 2020–21**, TRAIN 2017–19, 213 désaccords. Dans toutes les versions du codec, une seule combinaison déclenche les bascules : TWIN prévoit non-hausse, le censuré prévoit hausse et les deux morceaux ont le même sens. Pour la variante fraîche, 77 cas TRAIN et 81 bascules MONITOR.

| Bras | BA | Réparées / dégradées | Gain vs TWIN, IC 95 % mensuel |
|---|---:|---:|---:|
| TWIN | 56,317 % | 0 / 0 | référence |
| Direction seule | 51,840 % | 54 / 75 | [−7,173 ; −2,028] pp |
| Dernière transition | 54,083 % | 36 / 45 | [−4,956 ; +0,216] pp |
| Première transition | 52,502 % | 27 / 48 | [−6,002 ; −1,848] pp |
| Transition retardée de 7 jours | 54,080 % | 30 / 40 | [−4,865 ; +0,134] pp |

Une transition récente limite les dégâts par rapport au biais haussier du parent mais fait **−2,234 points** contre TWIN. L’écart frais–retardé n’est que **+0,003 point**. Cela ne qualifie ni l’accord ni le renversement de fin de journée comme information déterminante pour ces réparations; pas de nouveau seuil sur les mêmes jours. [Protocole](PROTOCOL.md). Rejouer le précontrôle UTC local, puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [twin_input.py](../20261212_valid_twin_reference_replay/check.py) et [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté. Réserve fermée.
