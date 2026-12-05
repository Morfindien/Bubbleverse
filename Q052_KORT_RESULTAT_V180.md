# Q052 V180 · Den sjette sum er efterprøvet

**FORTSÆT · Matematikmotor 2.4.0 til V181.** V180 har efterregnet det betingede V179-resultat for det fastlåste simulationspar. Den gemte parforskel i Thomson-optisk dybde ligger over referencen efter hvert af de første seks hele intervaller, når summen begynder ved række 4860.

| Kontrol | Dimensionsløs optisk dybde |
|---|---:|
| Eksporteret parforskel minus reference efter seks intervaller | [+5,4252 × 10⁻¹⁰, +9,5114 × 10⁻⁸] |
| Nedre fejlgrænse fra den enklere kontrol | > +3,5222 × 10⁻¹⁰ |
| Syvende sum med seks forbedrede kildegrænser og den syvende celles arvede grænse | [−9,8545 × 10⁻¹⁰, +1,1288 × 10⁻⁷] |

Intervallerne er afrundet udad. For syvende sum skal referencens øvre grænse sænkes med mere end den eksakte tærskel i V181-handoffet, cirka 9,85444 × 10⁻¹⁰.

## Efterprøvning og afgrænsning

V180 kontrollerede de fælles SWIFT-grene, de tilstødende intervalgrænser og V75-starten. En særskilt produktgrænse på selve kontaktfladen gav større indadrettet hastighed end det bevægelige loft kræver på samtlige fem V62-celler. Kildens rekombinationsgrænse K gælder på de indhegnede modelbaner. Residualet for en rekonstrueret kurve indgår kun som kildekontrol. De arvede atomfysiske uligheder fra V77 og V97 indgår som præmisser.

Alle fem nyberegnede øvre integraler blev genskabt eksakt ved at evaluere den duale ulighed ved samtlige relevante rategrænser. V175's eksakte diagnosticerede eksportbrøker gav samme D₆. Første celle bruger V177's verificerede grænse. En frisk udpakning af Q052_KONTROLGRUNDLAG_V180.zip bestod `python -I verify_v180.py`. Fire vedhæftede V179-filer er identiske med GitHub-blobs. Den oprindelige V179-ZIP og eksportens rå CSV-filer var utilgængelige. Denne runde gennemførte en selvstændig efterregning ud fra de genfundne, hashkontrollerede kilder. Fuld genkørsel af det oprindelige ZIP og af råeksporten afventer de originale arkiver. [Projektversion](https://github.com/Morfindien/Bubbleverse/tree/fa21ab6a524acab67f14250bd3f48e81cec11a1c)

Beregningen gælder den samme antagne baggrund B★ og det matchede startpar. Den sjette enkeltcelles fortegn, fejlens kontinuerte maksimum og det oprindelige Q052-spørgsmål er fortsat åbne.

## Én næste opgave

V181 skal prøve, om det bevægelige elektronloft kan føres videre gennem række 4853 og sænke referencesummen nok til at afgøre fortegnet. Den syvende celle går ned til z ≈ 806,2. Brug det allerede beviste underskud ved række 4854 som indgangsbetingelse, efterprøv feltet i næste celle og fasthold de seks eksisterende certifikater.

## Journal og milepæle

V179-resultatet er optaget én gang. Journalens SoMe-indhold og læringstekst matcher de dokumenterede hashes. Den faglige milepæl og M019 deler den eksisterende pakke. Offentliggørelsesstatus er ubekræftet. V180 tilføjer et heuristisk arbejdsskøn på 51 point, samlet 19.054 og 946 til 20.000. Filerne er klar til manuel GitHub-upload.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?
