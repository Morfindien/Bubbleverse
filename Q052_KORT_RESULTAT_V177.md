# Q052 V177 · Den femte sum ligger over referencen

**FORTSÆT.** For det fastholdte simulationspar er den eksporterede forskel i akkumuleret Thomson-optisk dybde efter fem hele intervaller større end kildemodellens reference. De første fem summer fra række 4860 er dermed sikkert positive. V177 afgør fortegnet ved række 4855. De første fire var allerede afgjort i V175.

| Kontrol | Dimensionsløs optisk dybde |
|---|---:|
| Eksporteret femte sum, eksakt | 13865372637 / 72057594037927936 |
| Tidligere fejlinterval, udad afrundet | [−8,792 × 10⁻¹⁰, +7,736 × 10⁻⁸] |
| Krævet reduktion af referencens øvre grænse | Strengt over 8,7911768051 × 10⁻¹⁰ (tilnærmet tærskel) |
| Opnået reduktion | ≈ 1,695100262 × 10⁻⁹ |
| Nyt fejlinterval, udad afrundet | [+8,1598 × 10⁻¹⁰, +7,7065 × 10⁻⁸] |
| Nedre fejlgrænse med den enklere kontrol | > +6,4130 × 10⁻¹⁰ |

Optisk dybde er dimensionsløs. Her er fejlen D₅−I₅, hvor D₅ er den eksporterede ændring i L minus ændringen i R, og I₅ er samme pars kildeintegral ved de samme endepunkter. Positiv betyder, at den eksporterede parforskel er større. Endepunkterne er z ≈ 809,6825 og 807,195. Der mangler en eksporteret værdi ved z = 810. Begge sammenligninger begynder derfor ved den højeste gemte række 4860.

## Hvilken ændring afgjorde fortegnet?

| Kildens øvre integralgrænse efter fem celler | Øvre grænse, rundet op |
|---|---:|
| V173/V175, oprindeligt | 1,932999 × 10⁻⁷ |
| V167-cellevarighed og vægtgrænser på 544 delintervaller | 1,930964 × 10⁻⁷ |
| Dertil V75's lokale elektrongrænse på første celle | 1,925761 × 10⁻⁷ |
| Dertil ny elektrongrænse på de fire følgende V62-celler | 1,916048 × 10⁻⁷ |

Den eksporterede værdi er cirka 1,924207 × 10⁻⁷. Kun sidste trin i denne sammenligning får referencens loft under eksporten. Ved overgangen fra V54 til V62 viser V75, at elektronforskellen allerede ligger mere end 6,3 × 10⁻⁹ under q = 10⁻⁶. På alle fire V62-celler tillader begge arme kun SWIFT-grenen. En lokal temperaturgrænse og en eksplicit sammenligning af rekombinationsraterne viser, at løsningen ikke kan krydse tilbage op gennem q−6,3 × 10⁻⁹. Fortegnet følger ved at integrere dette loft mod en positiv vægt. Beviset kræver kun en afledt med det rigtige fortegn ved selve grænsen.

Den enklere kontrol bruger det største tilladte bidrag pr. tidsenhed i hver celle og cellens maksimale varighed. Den detaljerede kontrol fordeler de tilladte varigheder på delintervaller under den samme samlede tidsgrænse. Begge bruger samme fysikpræmisser. Beregningen gælder den valgte fælles baggrund B★ og det matchede startpar. Fortegnet efter seks intervaller samt de kontinuerte maksimumsfejl i hele Q052 er åbne. Ingen ny native simulering eller observation indgår.

## Reproduktion og næste motor

De fem V176-filer matcher projektversionens Git-blobs. V62 og V75 matcher de historiske arkividentiteter. En frisk udpakning genkørte V175 med sine forgængere og genskabte V177-certifikatet byte for byte. Udpak Q052_REPRODUKTION_V177.zip og kør `python -I verify_delivery.py`. PROOF.md indeholder ulighederne, enhederne og de genbrugte antagelser. SHA-256 for certifikatet er `3560c39be0c0cc6bea8696ce5f0a51ff922cb4a6caf4d40c080c9c99795cf337`.

**V178 · Resultatindtag og routing 2.4.0** skal efterprøve barrieren og de to øvre grænser, journalføre resultatet én gang og vælge én efterfølgende opgave. Den øvrige case er åben. Aktivitetsskønnet er 95 point, samlet 18.866, med 134 til 19.000. Den faglige milepæl udløste SoMe-pakken.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

[Fastlåst projektversion](https://github.com/Morfindien/Bubbleverse/tree/21d644861c8b6f8793ee191794f0733332b4706b)
