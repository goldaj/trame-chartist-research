# D1-537 TURNQUOTA — clause qui se ferme après deux changements de signe

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/turnquota_d1.py)

La frontière est propre à la séquence : deux bascules non nulles scellent le mot. Le suffixe ouvert est censuré. Un témoin conserve le multiensemble des durées et la position du suffixe mais tourne les durées des mots fermés. Une fixture trouve des chemins à mêmes marges où le nouveau token diffère ; muter tout ce qui suit un préfixe n'y déplace aucun événement déjà fermé.

Les 1 706 jours ajustés donnent 5 288 mots fermés (3,1 par jour), et un suffixe reste ouvert dans 1 365 (80 %). La grammaire réelle change 104 décisions par rapport au témoin.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Frontières réelles | 53,503 % | 0,248376 |
| Durées tournées | 54,105 % | 0,248386 |
| Marges seules | 53,698 % | 0,248035 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, −1,017 point, IC mensuel 95 % [−2,876 ; +0,881]. Le découpage est réel et causal, mais ne bat ni la disposition des durées témoin ni TWIN. Deux replays exacts, archive de prédiction privée, réserve fermée.
