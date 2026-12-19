# Q052 V192 · Kontrol af V191

**V191 optages betinget.** De elleve tidligere summer har fortsat positive nedre grænser. Efter tolv intervaller rummer grænserne nul. Det gælder også for det tolvte interval alene. Vi har ikke påvist et fortegnsskift. Q052 er åben.

Det dokumenterede resultat angår metoden. Når loftet for de første elleve intervaller er låst, og vi fastholder V191’s begrænsning af elektronkorrektionen, kan en finere opdeling af interval 12 alene ikke bevise en positiv sum.

| Størrelse | Kontrolleret værdi |
|---|---:|
| Gemt ændring D₁₂ | 4036036685 / 9007199254740992 |
| Arvet loft U₁₁ | ≈ 4,12068223073 × 10⁻⁷ |
| Krav til loft for 12. interval | strengt under D₁₂ − U₁₁ ≈ 3,60218625191 × 10⁻⁸ |
| V191’s loft for 12. interval | ≈ 3,63463113349 × 10⁻⁸ |
| Restgab til nul | ≈ **3,244488158 × 10⁻¹⁰** |
| Samlet, gemt minus reference | [−3,24449 × 10⁻¹⁰, +1,98121 × 10⁻⁷] |
| Interval 12 alene | [−5,40462 × 10⁻¹⁰, +1,65896 × 10⁻⁸] |

De to sidste intervaller er afrundet udad. Alle optiske forskelle er dimensionsløse. De eksakte brøker står i Q052_EVIDENS_V192.json. Grænserne beskriver matematisk usikkerhed under antagelserne. De angiver ingen sandsynligheder.

## Kontrol af beviset

1. **Data.** Alle fire vedhæftninger, de seks output og de otte registrerede input fra V191 er kontrolleret. Journalen indeholder hele V190 uændret. V36-historikkerne er identiske med de oprindelige CSV-filer. Vi beregnede Pᵢ = τ_L,i − τ_R,i for q = 10⁻⁶ og 0. D₁₂ = P₄₈₆₀ − P₄₈₄₈ svarer præcis til summen af de tolv ændringer. U₁₁ er genskabt fra første celle, V186’s otte efterfølgende bidrag samt V187 og V189. Ingen af disse lofter blev ændret.
2. **Tid og enheder.** Den fælles reference B★ er positiv med H voksende i z. Vi kontrollerede række 4848 på [a,b] ≈ [803,7125, 804,21] med naboerne 4847 og 4849. De faktiske tidsgrænser følger af den gemte tidsafstand minus V167’s signerede fejl. V66, V173 og V175 stemmer overens. Omregningen med c/Mpc giver H i [3,1405452, 3,1470923] × 10⁻¹⁴ s⁻¹. Række 4847 bruges alene til tid.
3. **Rate og kontakt.** I begge arme fortsætter V62-række 10 fra række 9 med SWIFT som eneste tilladte gren. Temperaturtesten, startbindinger og positive nævnere består. Efter udvidelse af tæller og nævner er N−kD affin i hver af de fem variable, når de andre fastholdes. Med positiv nævner er det derfor nok at teste begge uligheder ved hjørnerne. Vi kontrollerede alle 1.440 hjørner i 5 × 9 bokse og derefter 5.760 i 10 × 18 bokse. Begge kontroller støtter K ∈ [2280,8919, 2337,9414]. Den finere kontrol ændrer ikke det optagne loft.
4. **Elektronkorrektion.** Vi videreførte s₀ fra V189, verificeret i V190. Med S = s₀ + 4,7 × 10⁻⁹ følger s(a) ≈ 5,726255015 × 10⁻⁸ < S. Vi efterprøvede både den oprindelige kontaktulighed og en alternativ nedre grænse, der bevarer det positive kvadratiske led. Sidstnævnte giver en hastighed over 7,424838 × 10⁻⁶, større end β = 7,424831 × 10⁻⁶. Den strenge ulighed gælder også ved lighed i starten. De tidligere beviser for temperaturorden og kontakt er fortsat forudsætninger.
5. **Kontinuert loft.** Sæt y = b−z, L = b−a og lad g(y) være V191’s aftagende kubiske øvre funktion i denne koordinat. For en vægt mellem p₋ og p₊ med tid højst T kan den akkumulerede vægt W(y) højst være min(p₊y, T−p₋(L−y)). De to grene mødes ved z ≈ 803,949027666. Ved delvis integration er loftet g(L)T plus integralet af −g′(y) gange denne stykvise grænse. Eksakt integration af polynomierne giver samme brøk som V191’s beregning i z. Også beregningerne med 8, 16 og 32 dele stemmer.
6. **Begrænsningens rækkevidde.** For en øvre funktion C(1+z)²(q−s) med s ≤ S₀ = s₀+10⁻⁸ er integralet af denne funktion mindst C_min(1+a)²(q−S₀)T_min. Det overstiger den nødvendige tærskel D₁₂−U₁₁ med mere end 1,96810 × 10⁻¹². Vi kontrollerede også uligheden ved at isolere s. Dette lille overskud gælder kun hjælpefunktionen. Det er hverken restgabet i tabellen eller en nedre grænse for den fysiske kilde. Et negativt fysisk resultat kan ikke udledes heraf.

## Reproduktion og afgrænsning

V191’s certifikat er genskabt byte for byte. En ren udpakning med nybygget MPFR 4.2.1 genskabte også V192’s kvittering byte for byte. Kontrollen deler rådata, atomare tabeller og fysiske antagelser med V191. W51-M1 er holdt uden for afgørelsen. Ingen ny simulering eller astronomisk observation indgår.

En fuld valideret bane, de realiserede kontinuerte maksima for |Δxₑ| og |Δτₜ| og sammenligningen med Q051 mangler. Ved z = 810 findes ingen direkte eksporteret optisk dybde. Den samlede test begynder ved den første gemte række 4860, z ≈ 809,6825. Den forudsætter en matchet start ved 810 og samme tilladte B★. De elleve summer fra fælles start er indbyrdes afhængige.

## Næste afgørelse · V193

**Matematikmotor 2.4.0 er klargjort.** Afprøv ét skærpet samlet loft for de første elleve intervaller ved samme endepunkt 4848 for summen af tolv. Fasthold V191’s loft for interval 12 og dets forudsætninger. Bevar første celles loft. Undersøg, om en sammenhængende, valideret overførsel af elektronunderskuddet med skærpede K-grænser og tidsvægte i række 4858 til 4849 kan sænke U₁₁ nok. Giv et efterprøvbart bidrag pr. celle og kontrollér summen med en anden metode.

Med det tolvte loft uændret skal det nye U₁₁ ligge strengt under ca. 4,11743774257 × 10⁻⁷. Det svarer til en reduktion på mere end restgabet i tabellen. Den eksakte tærskel findes i opgaven. Lighed giver nul. Valget ændrer netop den forudsætning, V191 holdt fast. V193 er ikke kørt.

## Sagsregistrering

2026-12-19T17:12:52+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1  
Q052-V192-INGEST-d18936ef31059b59606d36adf91b0da402726cb0bbd7c0610a6ece03310f996a

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

GitHub main blev kontrolleret ved 2df8bd21a1a2b780a7fd29b3a4baaf9c523a8c77. V190-opgaven og kortresultatet matcher de lokale filer. V191-opgaven, rapporten og manifestet var ikke tilgængelige på de afprøvede stier. Vi brugte det verificerede V191-arkiv og vedhæftningerne. Kontrollér V191 ved synkronisering. Der er ikke skrevet til GitHub.

Saldoen stiger fra 19.604 med 42 skønnede aktivitetspoint til 19.646. Der mangler 354 til 20.000. V191’s SoMe-pakke og læring er bevaret. V192 bekræfter det samme faglige resultat, så der er ingen ny udgivelsespakke.
