# Q052 V178 · Den femte sum er efterprøvet

**FORTSÆT · Matematikmotor 2.4.0 til V179.** V178 accepterer V177's betingede resultat for det fastlåste simulationspar. De første fem summer fra række 4860 er sikkert positive. Den sjette, ved række 4854, er den første uafgjorte sum.

| Kontrol | Dimensionsløs Thomson-optisk dybde |
|---|---:|
| Eksporteret parforskel minus reference efter fem hele intervaller | [+8,1598 × 10⁻¹⁰, +7,7065 × 10⁻⁸] |
| Nedre fejlgrænse med den enklere kontrol | > +6,4130 × 10⁻¹⁰ |
| Sjette sum med V177's fem indsnævringer og sjette celles arvede boks | [−4,3185 × 10⁻¹⁰, +9,5114 × 10⁻⁸] |

Intervallerne er afrundet udad. Ved den sjette sum skal den øvre referencegrænse sænkes med mere end den eksakte tærskel i V179-handoffet, cirka 4,31842242049 × 10⁻¹⁰.

## Kontroller og forudsætninger

V177 blev genskabt byte for byte fra en frisk udpakning sammen med de indlejrede V175-, V173- og V171-kontroller. En separat rationel beregning kontrollerede den eksakte eksport direkte fra begge arme og fandt de samme øvre integralgrænser. Kontrollen brugte en dual ulighed for delintervallernes positive varigheder og den samme V167-grænse på deres sum. Hele-celle-kontrollen brugte den maksimale delintervalrate gange varighedsloftet for hver celle.

På de fire V62-celler bekræftede indtaget fælles SWIFT-gren, eksakte intervalgrænser og positive temperatur-, baggrunds- og rateforudsætninger inden for det arvede bevis. Et direkte intervalprodukt efterprøvede fortegnet ved elektronloftet, og begge indgangsbetingelser blev afstemt mod V75. De atomare tabellers hældninger og fælles kildepræmisser bruges fra V77/V97. Beregningen gælder den samme antagne baggrund B★ og det matchede startpar. Den diagnostiske værdi ved z = 810 mangler. Ingen ny native simulering eller observation indgår.

Fire vedhæftede V177-filer matcher projektets GitHub-version. V177's reproduktionspakke blev verificeret fra arkivkopien. Udpak den og kør `python -I verify_delivery.py` for hovedkontrollen. Indtagets særskilte eksakte kontrolværdier står i V178-evidensen. [Kontrolleret GitHub-version](https://github.com/Morfindien/Bubbleverse/tree/95ff6823237c20f42b3a54e11e958aeba34c6114)

## Én næste opgave

V179 skal afprøve referencegrænsen frem til række 4854, fra z ≈ 809,6825 til z ≈ 806,6975. Første skridt er at kontrollere elektronloftet i den ekstra celle og integrere med den samme positive tidsvægt. Hvis det ikke er tilstrækkeligt, skal V179 dokumentere en skarpere lokal kildegrænse eller opgøre præcist, hvilken præmis der mangler. Kontinuerte maksimumsfejl og den fulde Q051-sammenligning er fortsat åbne.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Journal og point

V177-resultatet er optaget én gang. Indtagets heuristiske arbejdsskøn er 47 point. Summen er 18.913 med 87 til 19.000. V177’s SoMe-pakke og læringsforklaring er bevaret. V178 udløste ingen ny pakke. De fem nye versionsfiler er klargjort til manuel tilføjelse ved projektets rod.
