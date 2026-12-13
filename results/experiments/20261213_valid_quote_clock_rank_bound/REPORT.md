# VALID · Le même numéraire s’annule à la même heure, pas avec un décalage

Avec un processus unique borné à un déplacement par pas, l’incertitude ajoutée à une paire est exactement **l’écart absolu de ses âges**, pas leur somme. Les pas partagés s'annulent ; tous les autres peuvent aller dans l’un ou l’autre sens. La relation centrale survit si sa marge dépasse à la fois cette différence d’âge et l’incertitude locale totale. La règle des voisins adjacents reproduit le classement complet dans toutes les **27 000** configurations et **1 944 000** perturbations.

Supposer toutes les horloges synchrones certifie **40 500** relations, dont **15 840** à tort. La borne ajustée en certifie **24 660** ; supposer des déplacements indépendants à chaque source n'en certifie plus que **12 240**, en perdant **12 420** relations pourtant certaines. Classements totaux respectifs : **3 240 / 708 / 216**. Exemple : valeurs −1 et −2 exactes, âges 1 et 0 ; l’ordre strict peut devenir égalité. Si les deux ont âge 1, le déplacement s’annule et le rang reste strict.

Vitesse fictive et horloges synthétiques : aucune calibration de FX réel ou de réception native. Pour une fusion multi-marché, conserver les dates de cotation dans la conversion et séparer le témoin qui désynchronise les sources. Ce n'est pas un score prédictif. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
