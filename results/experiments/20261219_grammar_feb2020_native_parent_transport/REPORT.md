# Nouveau jour : avantage de reconstruction plus petit, ancre toujours nécessaire

[Protocole](PROTOCOL.md), [code](check.py). Bitstamp BTC/USD UTC, 3 février 2020. Les trois requêtes sont revenues HTTP 200 : 24 bougies H1 natives et 1 440 bougies M1 natives, aucun trou ni doublon. Les 24 parents correspondent exactement en O/H/L/C/volume avant toute exclusion. Le contrôle a donné deux sorties identiques.

| Traitement | Masques | Ambigus | Rejetés | Singleton faux |
|---|---:|---:|---:|---:|
| Sans parent, ouverture connue | 1 440 | 121 | 0 | 0 |
| Parent natif exact, ouverture connue | 1 440 | 98 | 0 | 0 |
| Parent de l’heure précédente, ouverture de l’heure testée | 1 380 | 106 | 180 | 0 |
| Minute zéro masquée, ouverture certifiée | 24 | 16 | 0 | 0 |
| Minute zéro masquée, ouverture non certifiée (règle conservatrice) | 24 | 24 | 0 | 0 |

Le vrai parent résout **23 ambiguïtés sur 121 (19,0 %)**, bien moins que les ~95 % du lot précédent. Les 180 rejets du parent précédent ne sont pas 180 singletons faux ; aucun n'a été observé sur ce lot, ce qui ne contredit pas le [contre-exemple synthétique](../20261219_grammar_native_parent_mask/INTEGRITY.md). Quand l'ouverture est inconnue, la règle retourne toujours l'état indéterminé : 24/24 ne mesure donc pas une impossibilité de déduction dans tous les cas.

Reproduction : requêtes `/api/v2/ohlc/btcusd/` sur la journée UTC pour H1 (step=3600, limit=24), puis les deux demi-journées pour M1 (step=60, limit=720 ; bornes de fin exclusives moins une seconde). `python check.py <dossier>` lit h.json, a.json et b.json. SHA-256 des réponses dans l’ordre :
- `374a6bf25a5747c51ed7d92462b305d83a3f3773e83ab45ad96ba2685e8606e0`
- `6421383adddfd8e985ac911ac5d9afebc153034de126169d26ffdc89ab4b4d8d`
- `124ede3550f921318a0ca29981c38313c3c753753b10543caf6cce72ee232591`

Le parent ne peut être utilisé pour reconstruire son heure qu’une fois clôturé et disponible ; on ne connaît pas ici son heure de réception historique. Ce contrôle concerne le nettoyage de données, pas la prévision. Aucun accès à la réserve ni promotion.