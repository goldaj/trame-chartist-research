# D1-548 ECHOINSIDE — une mèche ouvre et le retour confirme

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/echoinside_d1.py)

La mèche sort d'un seul bord, la clôture reste dedans ; l'hypothèse se confirme uniquement si la bougie suivante est entièrement dans le couloir. On ne suppose pas d'ordre de passage si les deux bords sont dépassés. Une ouverture à la fin reste non résolue. Les fixtures vérifient que le placement des confirmations compte et que la suite ne réécrit pas un mot clos.

Dans 1 706 fenêtres ajustées, 3 803 ouvertures (fenêtres recouvrantes), 262 en attente et 1 284 confirmées, soit 36,3 % des ouvertures dont la prochaine bougie est connue. La rotation préserve les interprétations marginales mais change 864 signatures et **74 décisions**.

| Bras | Précision équilibrée |
|---|---:|
| Échos confirmés | 53,097 % |
| Confirmations décalées | 52,529 % |
| Marges seules | 52,800 % |
| TWIN | 54,521 % |

Contre TWIN, −1,423 point, IC mensuel 95 % [−3,542 ; +0,601]. L'amélioration face au témoin décalé (+0,568 point) n'est pas établie, et le Brier du candidat (0,248314) reste moins bon que celui de TWIN (0,247736). Deux replays exacts, réserve fermée.
