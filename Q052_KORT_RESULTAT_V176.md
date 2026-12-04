# Q052 V176 · Den femte sum er første uafgjorte fortegn

**FORTSÆT · Matematikmotor 2.4.0 til V177.** V175 er optaget én gang. Certifikatet blev genskabt byte for byte. Q052 er fortsat åben.

| Kontrol på 41 hele intervaller | Resultat i Thomson-optisk dybde |
|---|---:|
| Største absolutte forskel mellem eksport og ideal på én celle, række 4854 | < 1,092 × 10⁻¹⁷ |
| Største absolutte forskel mellem eksport og ideal i en sum, række 4825 | < 3,828 × 10⁻¹⁷ |
| Eksport minus kildereference efter alle 41 celler | [−1,667 × 10⁻⁷, +6,034 × 10⁻⁷] |
| Eksport minus kildereference efter fem celler, række 4855 | [−8,792 × 10⁻¹⁰, +7,736 × 10⁻⁸] |

Tallene er dimensionsløse og afrundet udad. Første hele celle er sikkert positiv, og de øvrige 40 enkeltintervaller indeholder nul. De første fire summer fra den højeste eksporterede knude er sikkert positive. De følgende 37 indeholder nul. Alle fortegnsklassifikationer stemmer med de ideelle integraler, når begge sammenligninger bruger startknude 4860 ved z≈809,6825. Forskellen mellem eksport og ideal kan opgøres som en eksakt brøk for hver celle og sum.

## Kontroller og forudsætninger

En frisk udpakning genskabte V175-certifikatet og kontrollerede hele kæden gennem V173 og V171. Den særskilte indtagskontrol beregnede alle korrektioner, summer, intervalender, maksimumsgrænser og vidner igen. Den afstemte V174’s journalpræfiks, V175’s publikation og aktivitetspost. Fire V175-filer matcher projektets hovedgren. Den eksakte reproduktionspakke blev hashverificeret fra arkivkopien, da GitHub-opslaget ved roden ikke returnerede den. Genskab resultatet med `python -I verify_delivery.py` fra V175-pakken. [Kontrolleret GitHub-version](https://github.com/Morfindien/Bubbleverse/tree/4c2a94d2232256ef887eb46cf118e16367aea5b8)

Den testede størrelse er den diagnostiske historiks kumulative optiske dybde, med L−R og kildebaseret reference under samme antagne faste baggrund B★ og matchede start. Det direkte eksportanker ved z=810 mangler. Den beskårne startcelle har den ideelle sammenligning fra V173. De realiserede kontinuerte Q052-maksima og deres Q051-sammenligning står åbne.

## Én næste opgave

V177 skal indsnævre kildeintegralet for de første fem hele intervaller og afprøve fortegnet ved række 4855. Den nuværende øvre referencegrænse skal sænkes med mere end cirka 8,79 × 10⁻¹⁰ for at bevise, at summen er positiv. Den nøjagtige tærskel står i handoffet. Brug først de eksisterende begrænsninger på referencens tidsafstande og de kildebaserede paneler. Hvis elektronparrets øvre grænse er flaskehalsen, skal en strammere grænse understøttes af kildebanens validerede start og lokale dynamik. Dokumentér den opnåede indsnævring og den første uopfyldte forudsætning, hvis fortegnet stadig er åbent.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Journal og point

Journalen bevarer V175 og tilføjer indtaget og den valgte V177-opgave. Nøgle `Q052-V176-INGEST-5e550511917751ae86498ed74d073eb34863f5bfbe44aeedf396f0d2ede9c40e`. Heuristisk arbejdsskøn 44 point, samlet 18.771 og 229 fra 19.000. V175’s eksisterende SoMe-pakke og læringsforklaring er bevaret. V176 udløste ingen ny pakke. Filerne er klargjort til manuel tilføjelse som nye versionsfiler ved projektets rod.
