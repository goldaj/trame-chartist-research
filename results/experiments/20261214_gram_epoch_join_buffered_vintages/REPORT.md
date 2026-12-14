# GRAM · Mettre en attente une valeur explicitement datée ne veut pas dire la publier

Sur **720 ordres de réception synthétiques**, le tampon par époque et révision émet exactement quand l'annonce d'ouverture et les deux champs de la nouvelle époque sont vus. Il finit avec la version la plus récente quel que soit l'ordre. Le témoin qui propage les champs sans filtrer l’époque crée au moins une paire contaminée dans **560** cas, et finit avec une mauvaise paire dans **600**, y compris des retours vers une ancienne révision. À l’inverse, écarter systématiquement les messages reçus avant l’annonce supprime entièrement **336** paires et retarde **192** autres.

Le tampon est sûr seulement si les messages portent effectivement un identifiant d’époque et une référence de version utilisable. Ne pas coller l’identifiant du prochain état sur une information ancienne, ni inférer une version absente à partir du premier horodatage. Ces limites s’appliquent à des sources asynchrones comme les échéances et taux, mais aucun de ces comptes ne qualifie une source de marché ni une prévision.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
