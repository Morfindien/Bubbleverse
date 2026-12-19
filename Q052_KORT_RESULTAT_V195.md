# BUBBLEVERSE — OVERLEVERING

**Q052 · V195 · Hvorfor interval 13 stadig er åbent**  
2026-12-19T22:24:52+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1

De første tolv summer fra samme start har fortsat positive nedre grænser. Efter tretten intervaller rummer grænserne nul. Vi kan derfor ikke afgøre, om forskellen stadig ligger over referencen. Vi kan heller ikke konkludere, at den er faldet under. Med de første tolv lofter fastholdt og samme grænse for elektronkorrektionen kan finere integration af det sidste interval alene ikke afgøre positivitet.

| Felt | Værdi |
|---|---|
| STATUS · TARGET_Q | FORTSÆTTER · Q052 · ACTIVE |
| WORKFLOW_STATE | READY_FOR_HANDOFF |
| SCIENTIFIC_STATE · TECHNICAL_STATE | INCONCLUSIVE · PASS_CONDITIONAL_SCOPED |
| Evidensgrænse | V194 og ét nyt slutpunkt 4847 · række 4846 kun til tid |
| Motor | BUBBLEVERSE.MATHEMATICS 2.4.0 |
| Næste motor | BUBBLEVERSE.RESULT_INGESTION_ROUTING 2.4.0 · V196 forberedt |

## Point og udgivelse

RUN POINTS 45 · TOTAL POINTS 19.795 · CYCLE PROGRESS 795/1000 · Næste pointmilepæl 20.000 · Afstand 205. RUN_ID LOCAL-Q052-V195-THIRTEENTH-PREFIX-SOURCE-UPPER følger Q052-ACTIVITY-V194-TWELVE-POSITIVE-INTAKE. Saldoen 19.750 er kontrolleret. Skønnet fordeles på analyse af kontakt og nødvendig tærskel (14), rater og integration (13), kilde- og arkivkontrol (4) samt alternativ summering og genkørsel (14). Der gives ingen point for formidling. Point måler aktivitet og afgør ingen faglige spørgsmål.

## ChatGPT-setupvurdering for næste trin

Linux x86_64, Python 3.12.16, GMP og MPFR 4.2.1 blev brugt her. Præcis modelindstilling er ukendt. Samme miljø og høj ræsonneringsdybde anbefales til kontrol af den strenge ulighed. Ingen HPC nødvendig. Uden MPFR kan check.py kontrollere de gemte brøker, men en ny ratekontrol kræver MPFR. Ved afvigelse isoleres den første svigtende overgang. Brug en enkel filkontrol til uændrede bilag.

## Samlet journal og spørgsmål

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V195.md viderefører hele V194 byte for byte. Den tidligere journal har SHA-256 a61b66dfba64ed1976e1deb7c40856166a71487fb045f2ce43d6e33b49523ec0. Den nye post rummer resultatet, udgivelsesteksterne og den danske læringsforklaring.

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Hvad blev afgjort?

Vi fastholder hillipop-ede_n3, fælles tilladt B★ med voksende ekspansionsrate, matchet start ved z = 810 og L med q = 10⁻⁶ minus R med q = 0. Sæt Pᵢ = τ_L,i − τ_R,i. De gemte ændringer summerer til D₁₃ = P₄₈₆₀ − P₄₈₄₇. I₁₃ er den integrerede forskel i kildens rater i stigende z fra ca. 803,215 til 809,6825. Forskellen G₁₃ = D₁₃ − I₁₃ er dimensionsløs. Et loft U₁₃ giver G₁₃ ≥ D₁₃ − U₁₃.

| Størrelse | Værdi |
|---|---:|
| D₁₃ fra de to historikker | 34852545615 / 72057594037927936 |
| Gemt ændring i interval 13 alene | ≈ 3,5586147015 × 10⁻⁸ |
| U₁₂ fra V194 | ≈ 4,4777753681 × 10⁻⁷ |
| Loft for interval 13 skal være strengt under D₁₃ − U₁₂ | ≈ 3,5898695800 × 10⁻⁸ |
| Oprindeligt loft fra V175 | ≈ 3,8474642449 × 10⁻⁸ |
| Nyt loft for interval 13 | ≈ 3,6162106884 × 10⁻⁸ |
| Nyt U₁₃ | ≈ 4,8393964369 × 10⁻⁷ |
| Samlet G₁₃ | **[−2,63412 × 10⁻¹⁰, +2,14495 × 10⁻⁷]** |
| Gemt minus reference, interval 13 alene | **[−5,75960 × 10⁻¹⁰, +1,63746 × 10⁻⁸]** |

De to intervaller er afrundet udad. Der skulle fjernes mere end ca. 2,575946650 × 10⁻⁹ fra det gamle loft. Den dokumenterede reduktion er ca. 2,312535565 × 10⁻⁹. Restgabet er **2,634110844 × 10⁻¹⁰** afrundet. Ved lighed bliver den nedre grænse nul. Certifikatets unresolved_gap angiver den eksakte brøk. Den øvre grænse for G₁₃ bruger den mindste af V175’s samlede øvre grænse og V194’s øvre grænse plus den nye celles øvre grænse. Der antages ingen statistisk uafhængighed.

## Beregning og modkontrol

1. **Tid og enheder.** Begge V36-historikker svarer byte for byte til arkivet. V66, V167, V173 og V175 stemmer for målcellen [a,b] ≈ [803,215 og 803,7125] og dens nabotider. T = Δη_native − δ med V167’s fortegnede tidsfejl. Nabocellernes Δz/T begrænser den monotone H i Mpc⁻¹. Omregning med c/Mpc giver [3,1374372 og 3,1439810] × 10⁻¹⁴ s⁻¹. Række 4846 leverer ingen optisk ændring til summen.
2. **Gren og rate.** V62-post 11 fortsætter post 10 i begge arme. Kun SWIFT er tilladt. Grenmargin, A og 1+DK er positive. J < 0,002002 < B = 0,01, og K_min·l₀² > P_max for den oprindelige nedre h-grænse l₀. Først bruges 4 × 8 bokse med rettet afrunding. Dernæst beregnes 5 × 9 × 32 hjørner. For de fem variable β_s, β_p, J₂, Λ og E er nævneren (β_s+Λ)(β_p+J₂)+3J₂β_p+(β_s+Λ+3J₂)E positiv. Når de andre variable holdes fast, er tæller og nævner affine i hver variabel for sig. Brøken har derfor et ekstremum i et hjørne. De ydre positive faktorer afgrænses separat. Vi får K mellem 2285,6261 og 2343,7193 pr. enhed u = ln(811/(1+z)).
3. **Elektroner.** Vi bruger udgangen fra V191 ved 4848, bevaret i V194. Lad d = h_L − h_R for ioniseret hydrogen, h = h_R og h₊ dens øvre grænse. Fra h′ ≥ −K_max h² fås l = 0,003700275006 ≤ h. De tidligere temperatur- og kontaktforudsætninger videreføres betinget. Det sikrede underskud starter ved s₀ ≈ 5,726255015 × 10⁻⁸. S = s₀ + 4,7 × 10⁻⁹. Ved d = −s bruges

       M = (1−B)q − 2S − Sq/l − h₊S/(1−h₊)
       −d′ ≥ K_min l M (1−h₊)/(1−h₊+S) > β = 7,322569 × 10⁻⁶
       s(z) = s₀ + β(b−z)/(1+b)

   Da ds/du ≤ β, er (d+s)′ negativ ved kontakt. Fra d+s ≤ 0 ved indgangen kan kurven ikke passere op gennem nul. Ved udgangen er s(a) ≈ 6,178960556 × 10⁻⁸ < S < q/2. En supplerende kontrol beholder S²-leddet i produktet. Dermed kan q−s(z) bruges som øvre elektronforskel.
4. **Integration.** Med den bredere indledende kontaktgrænse giver 8, 16 og 32 dele lofterne ca. 3,61825037, 3,61760999 og 3,61728618 gange 10⁻⁸. Direkte fordeling af tiden, en dual beregning og halesummer er enige. Ved den skærpede kontakt anvender vi f(z) = C_max(1+z)²(q−s(z)), positiv og voksende, og w = 1/H med p₋ ≤ w ≤ p₊. C og H har enhed Mpc⁻¹, så integralet er dimensionsløst. Sæt T = min(T_max, p₊(b−a)).

       c = b − [T−p₋(b−a)]/(p₊−p₋) ≈ 803,451550969
       U_celle = p₋ ∫[a,c] f dz + p₊ ∫[c,b] f dz

   Efter fradrag af f(c) er integranden til venstre ikke-positiv og til højre ikke-negativ. Brug de tilsvarende vægtgrænser og læg f(c)T til. Det giver loftet, også hvis den ekstremale vægtfordeling ikke er fysisk mulig. Stamfunktionen og Simpsons regel på hvert stykke er eksakt enige for dette tredjegradspolynomium. W51-M1 indgår ikke i afgørelsen.

## Hvorfor flere delintervaller ikke er nok

For enhver hjælpefunktion af ovenstående form med s(z) ≤ S er selv det mest gunstige integral af hjælpefunktionen mindst

    C_min(1+a)²(q−S)T_min ≈ 3,6042306891 × 10⁻⁸.

Det er mindst 1,43611 × 10⁻¹⁰ over den krævede tærskel D₁₃−U₁₂. Dette er en grænse for det integrerede **øvre skøn**. Det faktiske kildebidrag kan være mindre. For at denne hindring kan forsvinde med fast U₁₂, skal den tilladte grænse for s overstige q − (D₁₃−U₁₂)/(C_min(1+a)²T_min) ≈ 6,570017388 × 10⁻⁸. Det er kun et nødvendigt krav. En større tilladt grænse garanterer i sig selv ingen forbedring. Derfor er tabet af en garanti efter trin 13 foreneligt med alle tolv tidligere positive summer.

## Aktuel overlevering

**LOCAL-Q052-V195-ENVELOPE.** Efterprøv V195 for Q052 ved række 4847 med U₁₂ låst. Afstem V191-udgangen ved 4848, V62-post 11 i begge arme, tidsgrænser, H-enheder, K, kontakt, vægtloft og det eksakte restgab. Kontrollér særskilt grænsen for selve hjælpefunktionen og dens fortolkning. Stop efter én afgørelse eller ved første svigtende præmis.

V196 skal kontrollere både den opnåede grænse og den nødvendige betingelse med en separat beregning. Godkend den afgrænsede konklusion ved gyldige præmisser og overensstemmende brøker. Ved en brudt ulighed afvises det berørte led. Ved manglende input står kontrollen åben. Lever ét resultatindtag med evidens og fortsat journal. Ingen ny simulering eller udvidelse til interval 14. Q052 mangler fortsat en valideret fuld bane, optisk forankring ved z = 810, kontinuerte maksima og sammenligning med Q051. Ingen observationsdata indgår. T03 og T04 står fortsat åbne.

## Kilder, reproduktion og checkpoint

GitHub main ved 81a991e11030e5bba8663d6bb3bf5d72a7682bd6 matcher V194-opgaven og kortresultatet. V194-manifestet blev kontrolleret lokalt, da det ikke lå på den undersøgte GitHub-sti. Det tekniske resultat er reproduceret med bash replay.sh i en rent udpakket kopi af Q052_REPRODUKTION_V195.zip. Q052_PRAEFIKSCERTIFIKAT_V195.json har SHA-256 b3e58c5bb09149fefbbe63bb3865028943506aa771762fff1b75edb3aaec9f99. De to kontroller deler rådata og fysik. Vedhæftede Q052_RESULTATINDTAG_OPGAVE_V195.json henviser til indtagsmotoren i reproduktionspakken. Den er tilgængelig og endnu ikke kørt.

Kontraktkontrol med lokale felter, typer, filstier, status, Q-afgrænsning, integritet og point. Der foreligger ikke en formel validering mod et fælles maskinskema. UNVALIDATED_LOCAL_CONTRACT.

Den faglige milepæl Q052-SCI-V195-THIRTEENTH-LIMIT udløser Q052-V195-THIRTEENTH-LIMIT-PUBLIC-R1. Ingen pointtærskel er passeret. Q052_SOME_V195.zip har SHA-256 2469249780f56da5c172757849e7db877cc08ac0ee632f447c90aade1b6ef4ef. Hele tekstpakken og læringen står i journalen. Ingen øvrige kendte pakker afventer. Intet er offentliggjort eller skrevet til GitHub. Q052_OUTPUT_MANIFEST_V195.json indeholder filindeks og opdateringsforslag.
