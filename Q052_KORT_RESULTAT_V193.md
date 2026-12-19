# BUBBLEVERSE — OVERLEVERING

**Q052 · V193 · Positiv samlet forskel efter tolv intervaller**  
2026-12-19T17:23:09+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1

For det fastlåste simulationspar ligger den gemte ændring i forskellen i Thomson-optisk dybde mindst **3,12548 × 10⁻¹⁰** over kildereferencens bidrag. Vi har skærpet loftet for interval 2–11. Både første og tolvte loft og selve simuleringsdataene er uændrede. Fortegnet for interval 12 alene er uafgjort.

V191 og V192 viste, at finere opdeling af interval 12 alene ikke kunne afgøre positivitet med det gamle U₁₁ og den daværende elektronbegrænsning. V193 ændrer U₁₁. Derfor er resultaterne forenelige.

| Status | Værdi |
|---|---|
| STATUS / TARGET_Q | FORTSÆTTER · Q052 · ACTIVE |
| WORKFLOW_STATE | READY_FOR_HANDOFF |
| SCIENTIFIC_STATE / TECHNICAL_STATE | INCONCLUSIVE · PASS_CONDITIONAL_SCOPED |
| Evidens | V192 samt én ny beregning ved samme slutpunkt |
| Motor | BUBBLEVERSE.MATHEMATICS 2.4.0 |
| Næste motor | BUBBLEVERSE.RESULT_INGESTION_ROUTING 2.4.0 · V194 |

## Beslutning

Vi bruger hillipop-ede_n3, q = 10⁻⁶ i L og 0 i R, fælles tilladt B★ og matchet tilstand ved z = 810. Sæt Pᵢ = τ_L,i − τ_R,i. De tolv hele intervaller går fra det første gemte punkt 4860 til 4848. D₁₂ = P₄₈₆₀ − P₄₈₄₈. I₁₂ er det positive integral af kildens rateforskel i stigende z fra ca. 803,7125 til 809,6825. Forskellene i optisk dybde er dimensionsløse.

| Kontrol | Værdi |
|---|---:|
| D₁₂ fra begge historikker | 4036036685 / 9007199254740992 |
| Låst første loft | ≈ 3,8398048683 × 10⁻⁸ |
| Låst tolvte loft | ≈ 3,6346311335 × 10⁻⁸ |
| Tidligere U₁₁ | ≈ 4,1206822307 × 10⁻⁷ |
| U₁₁ skal være strengt under | ≈ 4,1174377426 × 10⁻⁷ |
| Nyt U₁₁ | ≈ 4,1143122547 × 10⁻⁷ |
| Nyt U₁₂ | ≈ 4,4777753681 × 10⁻⁷ |
| Tidligere restgab | ≈ 3,244488158 × 10⁻¹⁰ |
| Reduktion af U₁₁ | ≈ 6,369976005 × 10⁻¹⁰ |
| Samlet D₁₂ − I₁₂ | **[+3,12548 × 10⁻¹⁰, +1,98121 × 10⁻⁷]** |
| Interval 12 alene | [−5,40462 × 10⁻¹⁰, +1,65896 × 10⁻⁸] |

De to sidste intervaller er afrundet udad. For at opnå en strengt positiv grænse skulle reduktionen overstige det gamle restgab. Det gør den med ca. 3,125487847 × 10⁻¹⁰. Den øvre fejlgrænse kommer fortsat fra V192. De elleve tidligere positive grænser er bevaret eller forbedret. De gælder summer fra samme start og er indbyrdes afhængige.

## Bidrag fra de ti ændrede intervaller

s er det sikrede underskud i den ioniserede hydrogenfraktion. Kolonnerne for s og de to lofter er ganget med 10⁹. Sidste kolonne er ganget med 10¹². Tabellen er til læsning og er afrundet til nærmeste viste decimal. Afgørelsen bruger brøkerne i certifikatet.

| Interval | Række | s ind | s ud | Gammelt loft | Nyt loft | Reduktion |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4858 | 6,30000 | 11,51428 | 38,2280005 | 38,2117097 | 16,29085 |
| 3 | 4857 | 11,51428 | 16,66016 | 38,0294641 | 38,0026772 | 26,78692 |
| 4 | 4856 | 16,66016 | 21,73800 | 37,8337850 | 37,7963669 | 37,41812 |
| 5 | 4855 | 21,73800 | 26,74667 | 37,6410466 | 37,5927914 | 48,25512 |
| 6 | 4854 | 26,74667 | 31,68861 | 37,4508600 | 37,3919238 | 58,93619 |
| 7 | 4853 | 31,68861 | 36,56476 | 37,2631510 | 37,1936972 | 69,45380 |
| 8 | 4852 | 36,56476 | 41,37606 | 37,0778865 | 36,9980737 | 79,81275 |
| 9 | 4851 | 41,37606 | 46,12346 | 36,8950308 | 36,8050148 | 90,01596 |
| 10 | 4850 | 46,12346 | 50,80790 | 36,7145505 | 36,6144826 | 100,06798 |
| 11 | 4849 | 50,80790 | 55,43030 | 36,5363994 | 36,4264395 | 109,95991 |

## Bevis og følsomhed

1. **Data.** V192-opgaven og rapporten matcher GitHub main ved 8ea98b405f26eb05d9ea298e3f46ea38ccf2425a. Alle fire bilag er kontrolleret mod V192-arkivet. Matematikmotorens lokale kopinummer er 19, mens kontrolpakken bruger 18. Indhold og SHA-256 er ens. Vi genskabte U₁₁ fra V186’s første loft, V185’s otte efterfølgende lofter og V187 samt V189. V191’s loft for interval 12 stemmer med V192. Historikkerne har fælles z og η. Hver forskel i de to V36-eksporter stemmer med V173 plus korrektionen i V175.
2. **Tid og rater.** V167 afgrænser T = Δη_native − δ. Med positiv, voksende H i z afgrænser naboernes Δz/T målcellen. H er i Mpc⁻¹ ved integration og omregnes med c/Mpc til s⁻¹ i rateberegningen. For begge arme kontrolleres V62’s tilstandsovergange, SWIFT, positive grenmarginer og de arvede uligheder J < B = 0,01 og K_min·l² > P_max på den oprindelige boks. De tidligere beviser for temperaturorden og kontakt er forudsætninger.
3. **K.** Vi genberegnede 5 × 9 bokse pr. interval med 32 hjørner i hver. For fastlåste ydre faktorer er tæller og nævner hver affine i én af de fem variable ad gangen efter forkortelse af de kvadratiske led. Nævneren (β_s+Λ)(β_p+J)+3Jβ_p+(β_s+Λ+3J)E er positiv. Derfor er hjørnerne tilstrækkelige. De 14.400 kontroller giver samme hjørnegrænser som de tidligere særskilte kontroller. Nu indgår de i overførslen mellem intervallerne.
4. **Sammenhængende kontaktgrænse.** Lad h være højre arms ioniserede hydrogenfraktion, d = h_L − h_R, u = ln(811/(1+z)) og [a,b] den aktuelle celle. Vi starter med det tidligere godkendte s₀ = 6,3 × 10⁻⁹. Overgangen fra h′ ≥ −K_max h² giver en nedre grænse l, som kombineres med de allerede gyldige grænser ved at vælge den største. h₊ er det øvre loft. Sæt S = s₀ + 5,6 × 10⁻⁹. Under de arvede temperatur- og escape-uligheder gælder ved kontakt

       M = (1−B)q − 2S − Sq/l − h₊S/(1−h₊)
       −d′ ≥ K_min l M (1−h₊)/(1−h₊+S) > β
       s(z) = s₀ + β(b−z)/(1+b).

   Vi runder det nye h-estimat ned til 15 decimaler og β ned til 12 decimaler. Fordi ds/du ≤ β, kan d+s ikke passere op gennem nul. Ved hver udgang kontrolleres s(a) < S < q/2. Vi runder s(a) ned til 21 decimaler ved overførsel. En anden kontrol beholder det positive kvadratiske led i kontaktudtrykket. Ved række 4849 er den nye garanti ca. 5,54303 × 10⁻⁸, større end de krævede ca. 5,26751 × 10⁻⁸. Derfor kan vi anvende V191’s svagere indgang og fastholde det tolvte loft.
5. **Integral.** Funktionen f(z) = C_max(1+z)²(q−s(z)) er positiv og voksende. V66 og nabotiderne giver p₋ ≤ w = 1/H ≤ p₊. Med T = min(T_max, p₊(b−a)) og c = b − [T−p₋(b−a)]/(p₊−p₋) er et øvre loft

       p₋ ∫[a,c] f dz + p₊ ∫[c,b] f dz.

   Træk f(c) fra under integralet. Til venstre er forskellen negativ og til højre positiv. Brug de tilsvarende vægtgrænser og læg f(c)T tilbage. Det giver det viste loft, selv om den ekstreme vægt ikke realiseres fysisk. Simpson er eksakt for denne kubik. Hvert bidrag rundes op til 26 decimaler. W51-M1 indgår ikke.

## Kontrol uden skæringspunktet

En særskilt beregning bekræfter alle ti integraler med en stamfunktion. Som ekstra kontrol giver vi hele resttiden ud over minimumsvægten den maksimale rate f(b). Minimumsdelen beregnes med højre rektangler. Denne mere forsigtige test bruger intet skæringspunkt.

| Dele pr. interval | Nedre grænse for den samlede forskel, afrundet ned |
|---:|---:|
| 16 | +2,38463 × 10⁻¹⁰ |
| 32 | +2,75169 × 10⁻¹⁰ |
| 64 | +2,93522 × 10⁻¹⁰ |

Alle tre grænser er positive. Kontrollerne deler rådata, tabeller og arvede fysiske præmisser. En ren udpakning med nybygget MPFR 4.2.1 genskabte certifikatet byte for byte. Ingen ny simulering eller astronomisk observation indgår.

## Aktuel overlevering

Efterprøv V193 ved samme endepunkt 4848. Afstem det låste første og tolvte loft, alle ti overgange fra 4858 til 4849, ratehjørner, kontaktulighed, vægte og afrunding. Kontroller især indgangen til interval 12, det strenge tærskelkrav og summen med en anden metode. Stop ved første brist eller efter én begrundet afgørelse.

Accept kræver intakte præmisser, dokumenteret overførsel, uændrede yderlofter og D₁₂ > U₁₂. Afvis en ugyldig udledning ved første brist. Manglende verifikation eller en grænse, som rummer nul, giver ingen ny positiv afgørelse. Forventet resultat er én V194-kontrolafgørelse og journalpost. Ingen celle 13, ny simulering eller ny Q.

Q052 mangler fortsat en valideret fuld bane, de to kontinuerte maksima, det optiske anker ved 810 og den fulde sammenligning med Q051.

## Reproduktion, journal og point

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Q052_PRAEFIKSCERTIFIKAT_V193.json · SHA-256 5d7c9a5ac8e7656b97888291f5ee8f7067aac4e8e9852f952e3d4be76ba53e41. Q052_REPRODUKTION_V193.zip indeholder beregning, kontrol, input og næste motor. Anbefalet miljø er det prøvede Linux x86_64 med Python 3.12.16, GMP og MPFR 4.2.1. Ved manglende MPFR kan check.py kontrollere de arkiverede rater og optiske summer med eksakte brøker. Hjørneberegningen kræver fortsat MPFR. Præcist modelniveau er uobserveret. Ved modstrid isoleres den første berørte overgang.

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V193.md viderefører V192 byte for byte. Hændelsen LOCAL-Q052-V193-REBOUND-U11-FOR-FIXED-TWELFTH-CAP følger Q052-ACTIVITY-V192-TWELFTH-LIMIT-INTAKE. RUN POINTS 54, TOTAL POINTS 19.700, CYCLE PROGRESS 700/1000, næste tærskel 20.000, afstand 300. Det heuristiske aktivitetsskøn omfatter 8 for datakontrol, 24 for de ti sammenhængende kontakt- og rategrænser, 16 for integraler og kontrolsummer samt 6 for reproduktion og afgrænsning. Ingen tidligere aktivitet er gentaget i saldoen.

Den faglige milepæl Q052-SCI-V193-TWELVE-POSITIVE udløser Q052-V193-TWELVE-POSITIVE-PUBLIC-R1. Ingen pointtærskel er passeret. Q052_SOME_V193.zip har SHA-256 c3bca844eeefc9d3f0a2cbcc960bee32fa89f20fe2c82df6636cb4ac0baaf3dd. Hele tekstpakken og læringen står i journalen. Ingen øvrige kendte pakker afventer. Intet er offentliggjort eller skrevet til GitHub. Q052_OUTPUT_MANIFEST_V193.json indeholder filindeks og opdateringsforslag.
