# D1-404 CANCELAGE — une même amplitude nette, deux histoires
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/cancelage_d1.py) · [Agrégats](metrics.json)

Les deux grammaires conservent le même mouvement net après toute annulation. Annuler d'abord les mouvements les plus récents laisse un résidu âgé en moyenne de 5,53 h, contre 3,33 h si l'on annule les plus anciens. L'en-tête « âge du résidu » change dans 82,06 % des fenêtres ajustables. Il ne s'agit pas de mesurer des transactions réelles : seuls les mouvements des bougies sont décomposés.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| Annuler les plus récents d'abord | 53,801 % | 0,247418 | 234 |
| Annuler les plus anciens d'abord | 52,911 % | 0,247576 | 210 |
| Ordre permuté | 52,817 % | 0,247793 | 210 |
| Marges seules | 52,961 % | 0,247661 | 185 |
| TWIN | 54,521 % | 0,247736 | 0 |

Écart vs la file +0,890 point, IC 95 % par mois [−0,039 ; +1,845] point. Écart vs TWIN −0,720 point [−2,211 ; +0,808]. Le Brier est nominalement plus bas mais aucun gain directionnel n'est établi. 1 826 jours, dont 1 706 ajustables, réserve fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/cancelage_d1.py daily404/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `c063e015a70b22e8485bf5ec952ec2d9d9f001876c03292eac5aa052580760cf`, archive privée `46883f9cd26ffa0a29d4553ebae0c87603d0782dde9aaea88ddf54054ad34b8b`.
