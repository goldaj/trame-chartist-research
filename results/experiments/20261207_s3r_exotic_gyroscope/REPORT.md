# H1-297 GYROSCOPE : les rotations des retours ne battent pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_297_GYROSCOPE.md) gelé à `abae42a40ebc79bb8a64cc0ccef584f3d32370cf`. Le mot ajoute six valeurs : angles signés moyens et absolus moyens entre paires de retours adjacents dans des fenêtres de 8, 16, 32 heures. Le cas antipodal prend +π et écarte les vecteurs nuls. Bitstamp 2017–21 : 43 800 origines, 43 056 avec calibrage éligible.

GYROSCOPE 55,670 %, CUT 55,714 %, parité 55,678 % et amplitudes seules 55,714 %. 131 décisions changées pour GYROSCOPE contre 22 pour amplitudes seules ; IC95 % apparié vs CUT [−0,095 ; +0,007] point. Brier 0,2456423 contre 0,2456420, pas de gain qualifié.

`python -m research.s3r_exotic.gyroscope_h1_297 --out exotic297` ; deux replays CPU identiques. Fixtures d’échelle, angle antipodal, témoins, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte. Résultat exploratoire.
