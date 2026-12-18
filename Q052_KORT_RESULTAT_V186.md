# Q052 V186 · Ni hele intervaller fra første gemte punkt

**V185 optages betinget. Q052 fortsætter.** For det fastlåste simulationspar overstiger den gemte forskel i Thomson-optisk dybde den beregnede kildereference med mindst **1,16070 × 10⁻⁹** fra række 4860 til 4851 (z ≈ 809,6825 til 805,205). Begge beregninger bruger samme tilladte ekspansionshistorie B★ og samme matchede tilstand ved z = 810. Første direkte gemte optiske værdi ligger ved række 4860.

| Størrelse | Dimensionsløst resultat, afrundet udad |
|---|---:|
| Eksporteret parforskel D₉, eksakt | 12248997433 / 36028797018963968 |
| Grov nedre grænse for D₉ − I₉ | > +4,50526 × 10⁻¹⁰ |
| D₉ − I₉ med 16 delintervaller | [+1,16070 × 10⁻⁹, +1,47672 × 10⁻⁷] |
| Niende interval alene | [−3,84085 × 10⁻¹⁰, +1,72805 × 10⁻⁸] |

D₉ er ændringen i den gemte forskel L−R fra høj til lav rødforskydning, altså (L−R)₄₈₆₀ − (L−R)₄₈₅₁. I₉ er integralet fra den lave til den høje rødforskydning af den tilsvarende positive kilderate. L har målparameter q = 10⁻⁶ og R har q = 0. Den nedre grænse angiver den mindste dokumenterede afstand. Den præcise afstand kendes ikke.

## Hvad kontrollen viser

Alle 43 filer i startpakkens kontrolliste, de seks leverancer i V185-manifestet og de syv medlemmer af det arkiverede V185-arkiv stemmer. De første 10.239.328 bytes af V185-journalen giver V184-hashen 46871b36a3478bc6cd24b4a0a0456074586943a26cedca1c56ecfc6f8d1bd625. V184-opgaven, dens manifest, matematikmotoren og resultatindtagsmotoren er afstemt mod de arkiverede kontrolsummer. Journalens tillæg fra W51, FA2 og Mikami står én gang før V186.

**Baggrund og start.** V19/V24/V62 deler kildegrundlag. V73, V105, V167, V173, V175 og V185 kan knyttes til den samme fastholdte konfiguration. V66 binder den samme V62-pakke og V60-råidentitet. Begge arme har baggrunds-ID Q050-COMMON-BACKGROUND-92de319899bf911563aff4d1. I V36 er de 40.000 baggrundsrækker ens, og alle 4.861 gemte z- og η-koordinater er ens. Den eksakte start i h og temperaturforhold er afstemt direkte mod råfilerne. L bruger binary64(10⁻⁶) i eksporten og eksakt 10⁻⁶ i kildemålet. Den kendte differens er -3339/73786976294838206464000000. Den er ikke stiltiende sat til nul.

V22’s slutfejl føres ind i V23/V24 uden spring. V24’s slutintervaller ligger inden for begge V62-startbokse. V75’s første stykke fra 810 til række 4860 går forud for den optiske sum. Det næste stykke ender på 4859, hvor V62 begynder. De ens tabeller dokumenterer overensstemmelse mellem armene. Eksistens og anvendelighed af den tilladte B★ og den certificerede kildestart er stadig betingelser. En fuld fejlgrænse mellem den native bane og differentialligningernes løsning mangler fortsat.

**Monotoni og enheder.** Den positive Friedmann-gren i V105 dækker [800,810]. Med a = 1/(1+z) aftager stof- og strålingsled som henholdsvis a⁻³ og a⁻⁴. Hvert neutrinoled er proportionalt med a⁻⁴√(p²+a²m²), hvis logaritmiske hældning ligger mellem −4 og −3. Alle 11 knuder og vægte er positive. Skalarenergien har de/d ln a = −3X² ≤ 0. Med nul krumning og den fastholdte gren er H derfor positiv og voksende med z. Dette argument gælder kildeløsningen. Det kræver ingen monoton interpolation af programmets tabel.

For hver tidsafstand er V167-fejlen δ = T_native − T_kilde. Vi genfinder T_native fra V36 og V173 i Mpc. T_kilde ligger i [T_native−δ_max, T_native−δ_min]. Det harmoniske middel er Δz/T_kilde. Derfor giver den lavere nabos nedre middelgrænse og den højere nabos øvre middelgrænse en ramme om hele målcellen. Vi ganger H i Mpc⁻¹ med 299792458 m/s divideret med kildens Mpc-længde 3,085677581282 × 10²² m og indeslutter også binary64-konstanten. Efter udadrettet afrunding og snit med V62 og V19 stemmer alle otte intervaller eksakt med V185. Uden omregning er intervallerne adskilt. Række 4850 leverer kun en nabogrænse.

**Elektroner.** Vi arver V77/V97’s fortegn, atomare hældninger og temperaturorden, V75’s lokale bevis og V179’s loft på første optiske celle. Startunderskuddet er mindst 6,33222 × 10⁻⁹ og overstiger det anvendte 6,3 × 10⁻⁹. Temperaturvariablen y har ved indgang |y| < 0,001762. Begge arme har ubrudte overgange, kun SWIFT, positiv grenmargin og positiv 1+DK. For hver boks består J < 0,01 og K_min·l² > P_max.

En særskilt kontrol bruger fem z-bånd og ni H-bånd pr. celle mod V185’s fire og otte. De to rekombinationsbrøker har fælles positiv nævner og er lineær-brøkformede i hvert af fem rateinput. Derfor er de 32 hjørner tilstrækkelige ved fastlagte grænser for de positive koefficienter. De 11.520 eksakte hjørneberegninger giver efter snit med V62 intervaller inden for V185’s K-grænser. Kontrollen deler tabeller, udadrettet atomar interpolation og fysiske præmisser med V185.

For h = h_R over et rødforskydningsinterval [a,b] giver h′ ≥ −K_max h² den nedre grænse 1/(1/h_ind + K_max(b−a)/(1+a)). Her betegner a den lave rødforskydning i cellen. På kontaktfladen h_L−h_R = −s giver faktoren (1−h)/(1−h+s) annullation af fotoionisationsleddet. Vi efterprøver V185’s M og den nedrundede hastighed β. Desuden bruger vi den direkte produktgrænse i 16 h-bånd [x,y] med S = s_ind + 10⁻⁸ og B = 0,01.

    G = (1−y)/(1−y+S) · (1−Bq/(x+q)) · (1+(q−2S)/y−Sq/x²) − 1
    −(h_L−h_R)′ ≥ K_min x² G > β ≥ ds/du,    u = ln(811/(1+z))

Hver flade slutter under S. Den nedrundede udgang er dækket ved næste indgang. Tabellen viser tilnærmelser. Alle brøker til kontrol findes i evidensfilen.

| Slutrække | H i 10⁻¹⁴ s⁻¹ | β i 10⁻⁶ | Alternativ nedre hastighed i 10⁻⁶ | Samlet nedre afstand i 10⁻⁹ |
|---:|---:|---:|---:|---:|
| 4859 | Arvet første celle | — | — | 2,713792 |
| 4858 | 3,1716949–3,1782752 | 8,035 | 8,39887 | 2,130665 |
| 4857 | 3,1685743–3,1751511 | 7,926 | 8,28374 | 2,402744 |
| 4856 | 3,1654548–3,1720284 | 7,789 | 8,16917 | 2,360964 |
| 4855 | 3,1623367–3,1689069 | 7,678 | 8,05328 | 2,290354 |
| 4854 | 3,1592198–3,1657868 | 7,572 | 7,94146 | 2,132615 |
| 4853 | 3,1561042–3,1626678 | 7,467 | 7,83130 | 1,872986 |
| 4852 | 3,1529899–3,1595502 | 7,364 | 7,72282 | 1,544786 |
| 4851 | 3,1498768–3,1564338 | 7,262 | 7,61602 | 1,160701 |

**Optisk integration.** Først summeres det arvede første loft og maksimum af raten gange øvre varighed på de otte øvrige celler, begrænset af tidligere gyldige lofter. Dernæst beregnes 16 stigende rategrænser pr. celle med V66’s positive optiske konstant. For delvarigheder i [l,u] og samlet loft T er det største tidsbidrag fra de sidste 16−j paneler min((16−j)u, T−jl). Ved summation i dele fås et øvre loft. Differenser af nabosummerne giver en tilladt fordeling, der opnår loftet i det lempede problem. Dette reproducerer V185’s optimering uden at bruge dens sorteringsalgoritme. De ni kumulative nedre grænser er positive. Den øvre fejlgrænse følger af snittet med V175 og den optagne ottende grænse plus niende celle.

Efter begge kontroller genskabte den uændrede V185-verifikator alle 27.063 bytes med MPFR 4.2.1. SHA-256 er b3264e36d4b832db6754de4dee49a3173c75e12437535844bd2cb739cdac565a.

## Særskilte kontroller og åbne spørgsmål

Mikami T02 giver +1,21727 × 10⁻⁹ som nedre grænse med fastholdte barrierer. W51-M1 giver +1,24206 × 10⁻⁹ som særskilt kandidat. Begge er holdt uden for afgørelsen. Mikami T01 bruger M1, fjerner V175’s eksakte eksportkorrektion, lægger det rekonstruerede første delstykke til og tager snittet med V173. Intervallet fra 810 bliver [−6,35495 × 10⁻⁹, +1,40327 × 10⁻⁷]. Det omfatter nul. V186 afstemmer denne bogføring mod de arkiverede tal. Der er intet målt eller eksporteret anker ved 810.

Ingen ny observation eller native integration indgår. T03/T04, værtsgalakser og den åbne fortegnskonvention for supernovaer ændrer ikke afgørelsen. Den fulde native bane med valideret fejlkontrol, begge kontinuerte maksima og den samlede Q051-sammenligning er åbne. Ingen direkte eksport ved z = 810.

## Næste opgave · Matematikmotor 2.4.0 · V187

Afgræns D₁₀−I₁₀ ved række 4850 med samme start på 4860. Viderefør udgangsgrænsen fra 4851 gennem V62-række 8. Brug 4849 kun som ny nabo. Dokumentér de fælles koordinater, grænser for H, kontakt og optisk integral. Bevar de ni optagne fortegn. Ved manglende fortegn angives restgabet og første begrænsende led. Med det hidtidige loft og V175’s tiende celle kræves en reduktion på strengt mere end ca. 1,07639 × 10⁻⁹. Tærsklen er en beregning af det nødvendige fremskridt ud fra de eksisterende grænser. Den eksakte brøk står i opgavefilen. V187 er forberedt og afventer kørsel.

## Registrering

2026-12-18T22:59:44+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1 · Q052-V186-INGEST-b3264e36d4b832db6754de4dee49a3173c75e12437535844bd2cb739cdac565a

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

V186 tæller én ny kontrol med et skøn på 54 aktivitetspoint. Saldoen er 19.404. Der mangler 596 til 20.000. V185’s milepæl og formidling er allerede journalført. Ingen ny SoMe-pakke, publicering eller ændring på GitHub.
