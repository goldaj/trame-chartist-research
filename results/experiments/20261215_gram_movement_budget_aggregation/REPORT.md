# GRAM · Le reliquat conserve le nombre de seuils, pas leur instant

Sur **15 625** chemins synthétiques, reporter le reliquat de budget et conserver la variation absolue de chaque bloc grossier reproduit le compte et le reliquat à la maille fine sur **15 625/15 625** cas. Si le bloc ne conserve que son déplacement net, la version avec reliquat sous-compte le nombre de seuils dans **8 978** cas. Remettre le compteur à zéro sous-compte dans **3 008** cas à maille fine et **4 608** à maille grossière, même lorsque la variation absolue est disponible.

Collision : le déplacement net de `(2, −2)` est celui de `(0, 0)`, mais le mouvement absolu 4 dépasse un seuil de 3. À maille grossière, le reliquat n’invente ni l’ordre ni les dates de franchissement ; il ne conserve qu’un compte et un état de budget. Rejeu `python check.py`. Aucune prévision, aucun accès à la réserve.
