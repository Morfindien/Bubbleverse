# Q052 V179 · Den sjette sum ligger over referencen

**OVERLEVERING · FORTSÆT · Resultatindtag og routing 2.4.0 til V180.** Den eksporterede forskel i Thomson-optisk dybde mellem de to fastlåste simulationsforløb ligger over kildereferencen efter seks hele intervaller. Sammen med V177 er fortegnet nu afgjort ved hvert af de første seks endepunkter fra række 4860.

| Størrelse | Dimensionsløs optisk dybde |
|---|---:|
| Eksporteret sjette sum, eksakt | 2069078147 / 9007199254740992 |
| Krævet reduktion af referencens øvre grænse fra V178 | > den eksakte tærskel, cirka 4,31842 × 10⁻¹⁰ |
| Resterende afstand til fortegnsafgørelse med konstant elektronloft | cirka 1,69024 × 10⁻¹⁰ |
| Opnået reduktion fra V178 med det bevægelige loft | cirka 9,74365 × 10⁻¹⁰ |
| Eksport minus reference efter seks intervaller, afrundet udad | [+5,4252 × 10⁻¹⁰, +9,5114 × 10⁻⁸] |
| Nedre grænse med den enklere integrationskontrol | > +3,5222 × 10⁻¹⁰ |

D₆ er den eksporterede ændring fra høj til lav rødforskydning i L minus den tilsvarende ændring i R. I₆ er modellens kildeintegral for samme par på de samme seks intervaller. Begge starter ved række 4860, z ≈ 809,6825, og slutter ved række 4854, z ≈ 806,6975. Der mangler en eksporteret værdi ved z = 810. Resultatet forudsætter den samme antagne baggrund B★ og det matchede startpar. Fortegnet på fejlen i den sjette enkeltcelle, efter syv intervaller og maksimumsfejlen på hele banen følger ikke af denne beregning.

## Hvorfor den stærkere grænse holder

V62's gemte residual er beregnet på en stykkevis rekonstrueret kurve. Kildekoden leverer desuden en separat nedre grænse for rekombinationsraten over hele cellens tilladte tilstande. Den sidste grænse gør det muligt at sætte tal på, hvor hurtigt løsningen peger ind under det foreslåede elektronloft, hvis den rører det. Det er kontrolleret på fem sammenhængende V62-celler, hvor begge arme bruger SWIFT. V75 leverer startgrænsen ved overgangen fra V54. Den garanterede afstand under q vokser langs loftet fra 6,3 × 10⁻⁹ til over 1,3086 × 10⁻⁸. Afstanden er en bevist nedre grænse for q−Δxₑ.

Første optiske celle bruger V177's indhylling. For de næste fem giver den positive optiske vægt og V167's samlede cellevarigheder et øvre integral. Maksimeringen er efterprøvet med en dual ulighed. Også den enklere kontrol med cellens højeste tilladte rate gange dens maksimale varighed afgør fortegnet. Kontrollerne deler de samme fysikpræmisser.

## Kontrol og næste afgørelse

De fem V178-filer matcher den fastlåste GitHub-version. En frisk udpakning genkørte V177 og forgængerne og genskabte V179-certifikatet byte for byte. Udpak Q052_REPRODUKTION_V179.zip og kør `python -I verify_delivery.py`. Bevis, kode og data medfølger. Certifikatets SHA-256 er `809c7e0992be31799119f86738c861415bc1cc4c52a47ce8a2004f2b539250f5`. [Projektversion](https://github.com/Morfindien/Bubbleverse/tree/7118a56076a81bbb9e5b07036cec1376cc40a21e)

V180 skal efterprøve fortegnet under de dokumenterede betingelser, verificere begge milepæle og optage resultatet én gang. Q052 er åben. Aktivitetsskønnet er 90 point, samlet 19.003. Den faglige milepæl og M019 deler én SoMe-pakke. Filerne er klar til manuel GitHub-upload.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?
