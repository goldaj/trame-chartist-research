# Routeur causal de ressemblance des états COUNT

[Protocole](PROTOCOL.md) gelé au commit 82cdae0935c3d6dfb569938934ee57e54bfd39ea. 4 experts ajustés puis 4 sélecteurs figés, 24 rejeux, fixtures PASS (JS, horloge, distribution, préfixes), 16 SHA, aucune origine exclue, aucun repli sur 731 jours. BA en %.

| Fenêtre | N | LAST | FULL/OLD | NEW | JS | L1 | JS-LAG30 | JS-SWAP | Oracle OLD/NEW |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020–2021 | 731 | 57.362 | 59.011 | 51.341 | 57.675 | 56.017 | 56.547 | 52.677 | 78.514 |
| 2020–2020 | 366 | 59.651 | 59.829 | 50.217 | 61.511 | 58.089 | 60.684 | 48.536 | 78.767 |
| 2021–2021 | 365 | 55.642 | 58.478 | 52.421 | 53.681 | 53.712 | 52.057 | 57.218 | 78.284 |

Les deux experts divergent 345/731 fois, plafond oracle non causal 78,514 % : forte complémentarité, mais pas de détecteur validé. JS 57,675 % vs FULL/OLD 59,011 %, borne −3,929 pp. **2020 JS 61,511 % nominal**, OLD choisi 302/366, borne vs FULL −0,247 pp ; 2021 JS 53,681 %, OLD seulement 88/365, alors que OLD fait 58,478 %. Le rapprochement des états observés vers 2019 en 2021 n'identifie donc pas le bon expert directionnel ; la dérive de distribution P(X) n'est pas nécessairement celle de P(Y|X). LAG30 56,547 % et SWAP52,677 %, aucune confirmation. Ne pas sélectionner JS sur 2020 ni optimiser la fenêtre. [Agrégats](metrics.json), [code](run.py), pas de réserve ni promotion.
