# BUBBLEVERSE — OVERLEVERING

**Q052 · V191 · Efter tolv intervaller er fortegnet åbent**  
2026-12-19T10:57:06+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1

Summen lå over kildereferencen efter elleve hele intervaller under de fastlagte forudsætninger. Efter tolv rummer det skærpede interval nul. Vi kan hverken bevise et fortegnsskift eller fortsat positivitet. Vi kan derimod vise, hvorfor en finere opdeling alene ikke løser problemet med det arvede loft og den nuværende grænse for elektronbidraget.

| Status | Værdi |
|---|---|
| STATUS / TARGET_Q | FORTSÆTTER · Q052 · ACTIVE |
| WORKFLOW_STATE | READY_FOR_HANDOFF |
| SCIENTIFIC_STATE / TECHNICAL_STATE | INCONCLUSIVE · PASS_CONDITIONAL_SCOPED |
| Evidens | V190 samt denne ene afgrænsede beregning ved række 4848 |
| Motor | BUBBLEVERSE.MATHEMATICS 2.4.0 |
| Næste motor | BUBBLEVERSE.RESULT_INGESTION_ROUTING 2.4.0 · V192 |

## Hvad blev afgjort?

Sæt Pᵢ = τ_L,i − τ_R,i. Vi bruger de to V36-eksporter fra hillipop-ede_n3 med q = 10⁻⁶ i L og q = 0 i R, fælles tilladt B★ og matchet tilstand ved z = 810. D₁₂ = P₄₈₆₀ − P₄₈₄₈. I₁₂ er det positive integral af kildens rateforskel fra z ≈ 803,7125 til 809,6825. Forskellene i optisk dybde er dimensionsløse.

| Kontrol | Resultat |
|---|---:|
| D₁₂ fra begge historikker og summen af 12 tilvækster | 4036036685 / 9007199254740992 |
| D₁₂ | ≈ 4,4809008559 × 10⁻⁷ |
| Arvet U₁₁ | ≈ 4,1206822307 × 10⁻⁷ |
| Krav til loftet for interval 12 ved positiv nedre grænse | strengt under D₁₂ − U₁₁ ≈ 3,6021862519 × 10⁻⁸ |
| Gammelt loft for interval 12 | ≈ 3,8484129032 × 10⁻⁸ |
| Nyt loft for interval 12 | ≈ 3,6346311335 × 10⁻⁸ |
| U₁₂ | ≈ 4,4841453441 × 10⁻⁷ |
| Samlet D₁₂ − I₁₂ | **[−3,24449 × 10⁻¹⁰, +1,98121 × 10⁻⁷]** |
| Interval 12 alene, gemt minus reference | **[−5,40462 × 10⁻¹⁰, +1,65896 × 10⁻⁸]** |

De to intervaller er afrundet udad. Før beregningen krævede et positivt resultat en reduktion på mere end ca. 2,462266513 × 10⁻⁹. Vi opnåede ca. 2,137817697 × 10⁻⁹. Restgabet er ca. **3,244488158 × 10⁻¹⁰**. Ved lighed bliver den nedre grænse nul. En sikker positiv konklusion kræver en strengt større forbedring. Alle afgørelser bruger eksakte brøker.

## Grundlag og kontrol

1. **Historik og tid.** V190-opgaven og rapporten matcher GitHub ved 2df8bd21a1a2b780a7fd29b3a4baaf9c523a8c77. Journal, motor, rapport og opgave matcher V190-pakken. Rækkerne 4847, 4848 og 4849 har fælles z og η i L og R. V66, V167, V173 og V175 stemmer overens. Række 4847 bruges kun til nabotiden. T = Δη_native − δ med V167’s signerede fejl. Da H er positiv og voksende i z, giver naboernes Δz/T grænser for H i målcellen [a,b] ≈ [803,7125, 804,21]. I Mpc-enheder er w = 1/H. Omregning med c/Mpc giver H ∈ [3,1405452, 3,1470923] × 10⁻¹⁴ s⁻¹.
2. **Elektroner.** V62-række 10 fortsætter række 9 i begge arme. Kun SWIFT er tilladt. Grenmarginer, A og 1+DK er positive. J < 0,001909 < B = 0,01, og den arvede ulighed K_min·l² > P_max har positiv margin. Temperatur- og kontaktforudsætningerne videreføres betinget fra tidligere arbejde. Lad u = ln(811/(1+z)), h være højre arms ioniserede hydrogenfraktion, d = h_L − h_R og h₊ den øvre h-grænse.
3. **Rate.** Fire z-bånd og otte H-bånd med MPFR giver K ∈ [2167,2164, 2460,8037] pr. enhed u. Fem z-bånd og ni H-bånd giver med en anden algebraisk form K ∈ [2280,8919, 2337,9414]. For faste positive faktorer indeholder den fælles brøk fem variable, β_s, β_p, J₂, Λ og escape-leddet E. Nævneren er (β_s+Λ)(β_p+J₂)+3J₂β_p+(β_s+Λ+3J₂)E > 0. Tæller og nævner er hver affine i én variabel ad gangen, efter at J₂² er forkortet væk. Derfor ligger ekstrema ved hjørnerne. Vi tester alle 32 pr. boks og afgrænser de positive ydre faktorer særskilt. Snittet af de gyldige grænser bruges. Begge metoder deler de atomare tabeller.
4. **Kontakt.** Fra h′ ≥ −K_max h² fås med nedrunding l = 0,003720233636 ≤ h. V189’s udgang, optaget i V190, er s₀ ≈ 5,267510908 × 10⁻⁸. Vi skærper hjælpegrænsen fra S₀ = s₀ + 10⁻⁸ til S = s₀ + 4,7 × 10⁻⁹. Med den arvede temperaturorden og escape-ulighed fra kontaktbeviset er følgende tilstrækkeligt ved d = −s.

       M = (1−B)q − 2S − Sq/l − h₊S/(1−h₊)
       −d′ ≥ K_min l M (1−h₊)/(1−h₊+S) > β = 7,424831 × 10⁻⁶
       s(z) = s₀ + β(b−z)/(1+b)

   Der gælder ds/du ≤ β. Ved kontakt er (d+s)′ negativ, så d+s kan ikke passere op gennem nul. Ved udgangen er s(a) ≈ 5,726255015 × 10⁻⁸ < S < S₀ < q/2. En supplerende kontrol beholder det positive S²-led i produktet. Den oprindelige bredere beregning er gemt under baseline i certifikatet.

## Hvad finere opdeling kan og ikke kan ændre

Først bruges den oprindelige kontaktgrænse med β₀ = 6,967 × 10⁻⁶. Den højeste rate gange maksimal tid giver en nedre afstand på ca. −4,35110818 × 10⁻¹⁰. Hver opdeling nedenfor fordeler tilladt ekstra tid til de højeste rater først. En dual grænse og en anden summering fra den høje ende giver samme brøk.

| Beregning | Loft for interval 12, cirka |
|---|---:|
| 8 dele | 3,636702809 × 10⁻⁸ |
| 16 dele | 3,636054187 × 10⁻⁸ |
| 32 dele | 3,635726866 × 10⁻⁸ |
| Skærpet kontakt og kontinuert vægtoptimering | 3,6346311335 × 10⁻⁸ |

Med den skærpede β er f(z) = C_max(1+z)²(q−s(z)) en positiv voksende kubisk øvre funktion. Den anvendte varighed er T = min(T_max, p₊(b−a)). V66 og nabogrænserne giver p₋ ≤ w ≤ p₊. Vi tillader alle vægte i dette interval med samlet tid højst T. Den værste fordeling bruger p₋ før skæringspunktet c og p₊ efter det.

    c = b − [T − p₋(b−a)]/(p₊−p₋) ≈ 803,949027666
    U_celle = p₋ ∫[a,c] f dz + p₊ ∫[c,b] f dz

Træk f(c) fra under integralet. Til venstre er forskellen negativ, og til højre er den positiv. De to vægtgrænser giver derfor et gyldigt loft, når f(c)T lægges til igen. Fordelingen er en matematisk lempelse og behøver ikke at beskrive en fysisk H. Stamfunktionen er kontrolleret med eksakt Simpson-integration på hver del. W51-M1 er en særskilt diagnostik med ca. 3,6346253855 × 10⁻⁸ og indgår ikke i afgørelsen. Til den øvre fejlgrænse bruges det mindste af V175’s samlede øvre fejl og V190’s øvre fejl plus den nye celles øvre fejl.

**Første begrænsning.** For enhver øvre funktion af denne form med s(z) ≤ S₀ har selve loftsfunktionen et integral på mindst

    C_min(1+a)²(q−S₀)T_min ≈ 3,6023830623 × 10⁻⁸.

Det er over D₁₂−U₁₁ med mindst 1,96810 × 10⁻¹². Selv præcis integration af denne type loft kan derfor ikke bevise positivitet med U₁₁ fast. Dette er alene en nedre grænse for integralet af hjælpefunktionen. Den siger intet om en nedre grænse for det virkelige kildebidrag. Et andet elektronbevis eller et ændret samlet loft kan ændre vurderingen. De elleve tidligere betingede fortegn bevares.

## Aktuel overlevering

Efterprøv V191 for Q052 ved række 4848 med U₁₁ låst. Afstem historikker, V62-række 10, tider og H-enheder, hjørnegrænser for K, kontaktargument, skæringspunkt og det kontinuerte vægtloft. Kontroller særskilt beviset for, at finere opdeling alene er utilstrækkelig. Hold W51-M1 uden for afgørelsen. Stop efter én begrundet afgørelse eller første ugyldige præmis.

Accept kræver identiske startdata, korrekt fortegn og en gyldig udledning af interval og restgab. Ved forkert præmis afvises det berørte trin. Ved uafklaret datagrundlag tilbageholdes vurderingen. V192 skal levere én kontrolafgørelse og journalpost. Ingen ny simulering, intet trettende interval og ingen ny Q. En fuld vurdering af Q052 kræver fortsat den kontinuerte bane, begge realiserede maksima, ankeret ved 810 og sammenligningen med Q051. Der indgår ingen astronomiske observationer.

## Reproduktion, journal og point

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Q052_PRAEFIKSCERTIFIKAT_V191.json · SHA-256 d18936ef31059b59606d36adf91b0da402726cb0bbd7c0610a6ece03310f996a. Q052_REPRODUKTION_V191.zip indeholder de fastlåste input, beregning og kontrol. Linux x86_64, Python 3.12.16, GMP og MPFR 4.2.1. Genkørsel fra ren udpakning med nybygget MPFR gav byte-identisk certifikat. Samme miljø anbefales med en særskilt kontrol af hjørnebeviset og skæringspunktet. Ved manglende MPFR kan check.py kontrollere de optiske brøker alene. Modelniveau er ikke observeret. Ingen større beregningsressourcer er nødvendige for efterprøvningen.

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V191.md viderefører V190 byte for byte. Hændelsen LOCAL-Q052-V191-TWELFTH-PREFIX-SOURCE-UPPER følger Q052-ACTIVITY-V190-ELEVENTH-SIGN-INTAKE. RUN POINTS 46, TOTAL POINTS 19.604, CYCLE PROGRESS 604/1000, næste tærskel 20.000, afstand 396. Aktivitetsskønnet omfatter 7 for input og tid, 18 for rate og kontakt samt 21 for kontinuert optimering, begrænsningsbevis og genkørsel. Saldoen er afstemt. Ingen tidligere point gentaget.

Q052-SCI-V191-TWELFTH-LIMIT udløser Q052-V191-TWELFTH-LIMIT-PUBLIC-R1. Den nye indsigt er den konkrete begrænsning af metoden ved tolv intervaller. Ingen pointtærskel er passeret. Q052_SOME_V191.zip har SHA-256 1b95b9e79c98df458dc34ee0a49263017d047e7bc7286d83d015d490ad5bfb8f. Journalen indeholder hele pakken og læringsafsnittet. Ingen øvrige kendte udeståender i udgivelseskøen. Ingen publicering eller GitHub-skrivning. Indeks og filkontrol findes i Q052_OUTPUT_MANIFEST_V191.json.
