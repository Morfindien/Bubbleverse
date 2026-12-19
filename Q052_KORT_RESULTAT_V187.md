# BUBBLEVERSE — OVERLEVERING

**Q052 · V187 · Ti hele intervaller**  
2026-12-19T02:53:29+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1

Den gemte parforskel i Thomson-optisk dybde ligger mindst **7,12151 × 10⁻¹⁰** over kildereferencen efter ti hele intervaller. Det gælder ét fastlåst simulationspar fra første gemte punkt, række 4860 (z ≈ 809,6825), til række 4850 (z ≈ 804,7075). Det kræver den samme tilladte ekspansionshistorie B★ og en matchet start ved z = 810. Resultatet afventer formelt indtag i V188.

| Status | Værdi |
|---|---|
| STATUS / TARGET_Q | FORTSÆTTER · Q052 |
| WORKFLOW_STATE | READY_FOR_HANDOFF |
| SCIENTIFIC_STATE / TECHNICAL_STATE | INCONCLUSIVE · PASS_CONDITIONAL_SCOPED |
| EVIDENCE_BOUNDARY | Q052 til og med V186 og den afgrænsede beregning i V187 |
| PROMPT_ID / PROMPT_VERSION | BUBBLEVERSE.MATHEMATICS 2.4.0 |
| Næste motor | BUBBLEVERSE.RESULT_INGESTION_ROUTING 2.4.0 · V188 |

## Afgjort og ny information

Vi sammenligner L (q = 10⁻⁶) og R (q = 0). D₁₀ er den gemte værdi af L−R ved række 4860 fratrukket værdien ved 4850. I₁₀ er integralet af kildeparrets rate fra lav til høj z over samme strækning. Beregningen gælder dimensionsløse forskelle i optisk dybde. En grænse er hverken et målepunkt eller et skøn over den mest sandsynlige værdi.

| Kontrol | Værdi |
|---|---:|
| D₁₀ fra V36 og summen i V175 | 27111235613 / 72057594037927936 |
| D₁₀ − gammelt samlet loft | ≈ −1,076386 × 10⁻⁹ |
| Reduktion af loftet for den nye celle | ≈ 1,788537 × 10⁻⁹ |
| V186’s loft plus grov tiende celle, nedre afstand | > +6,13657 × 10⁻¹⁰ |
| V186’s loft plus 16 paneler, D₁₀ − I₁₀ | **[+7,12151 × 10⁻¹⁰, +1,64712 × 10⁻⁷]** |
| Tiende celle alene, gemt minus reference | [−4,48550 × 10⁻¹⁰, +1,70403 × 10⁻⁸] |

Det gamle loft var for bredt til at afgøre fortegnet. Med V186’s nedre afstand på ca. 1,160701 × 10⁻⁹ og den tiende celles laveste tilladte bidrag på ca. −0,448550 × 10⁻⁹ er der en positiv rest. De eksakte tal ligger i certifikatet. De ni tidligere fortegn er bevaret. Grænserne i de to sidste rækker er afrundet udad.

## Beregning og begrundelse

1. **Koordinater og tid.** V36’s to CSV-filer har fælles z og η ved alle benyttede punkter. Vi verificerede rækkerne mod V66, V167, V173 og V175. For naboceller og målcelle bruges T = Δη_native − δ med V167’s signerede tidsfejl. Da det samme positive H vokser med z, giver naboernes harmoniske middelværdier Δz/T nedre og øvre grænse. Række 4849 bidrager alene som nabo. Omregningen fra Mpc⁻¹ til s⁻¹ med c/Mpc, inklusive udadrettet afrunding af konstanterne, giver H i [3,1467650, 3,1533187] × 10⁻¹⁴ s⁻¹.
2. **Elektroner.** V62-række 8 fortsætter række 7 i begge arme. Kun SWIFT er tilladt. Grenmarginerne, H, A og 1+DK er positive. Vi arver V75, V77 og V97’s kontaktforudsætninger via V186. Temperaturtesten giver J < 0,001724 < B = 0,01, og K_min·l² > P_max. Fire z-bånd og otte H-bånd giver K i [2158,8652, 2447,6786] pr. enhed u. En alternativ beregning på fem gange ni bokse med 32 hjørner pr. boks ligger indenfor. Den bruger de ækvivalente brøker med fælles positiv nævner og deler de atomare tabeller med hovedberegningen.
3. **Kontakt.** Lad h være højre arms ioniserede hydrogenfraktion, d = h_L − h_R, u = ln(811/(1+z)) og [a,b] den tiende celles z-interval. Fra h′ ≥ −K_max h² fås h ≥ l = 0,003761681522 på cellen ved nedrunding. Brug V185’s eksakte udgang s₀ fra række 4851. Lad S = s₀ + 10⁻⁸ og h₊ være h’s øvre grænse. Ved d = −s bruges den arvede temperaturorden og escape-uligheden. Faktoren (1−h)/(1−h+s) annullerer fotoionisationsleddet i sammenligningen. Som i V181 fås følgende nedre grænse.

       M = (1−B)q − 2S − Sq/l − h₊S/(1−h₊)
       −d′ ≥ K_min l M (1−h₊)/(1−h₊+S) > β = 7,162 × 10⁻⁶
       s(z) = s₀ + β(b−z)/(1+b)

   Der gælder ds/du ≤ β, så d+s kan ikke passere op gennem nul. Ved indgangen kan der være lighed. Den strenge afledte ved kontakt dækker også det tilfælde. En særskilt produktgrænse over 16 h-bånd giver en hastighed over 7,51086 × 10⁻⁶. Udgangen er ca. 4,83133 × 10⁻⁸ < S < q/2.
4. **Optik.** Med den positive Thomson-konstant C fra V66 gælder r(z) ≤ C_max(1+z)²(q−s(z)). Højresiden vokser med z. Vi bevarer V186’s U₉ uændret. Først bruges højeste rate gange største varighed i den nye celle. Derefter begrænser vi hver delvarighed med V66 og deres sum med V167. Maksimum for den lempede opgave fås ved at give de højeste rater mest tilladt tid. En dual øvre grænse og en selvstændig summering fra den høje ende giver præcis samme brøk. Begge metoder deler fysik og tidsdata.

| Delintervaller | Øvre bidrag fra tiende celle, cirka |
|---:|---:|
| 8 | 3,67212005 × 10⁻⁸ |
| 16, valgt som i V185 | 3,67145505 × 10⁻⁸ |
| 32, kontrol | 3,67112080 × 10⁻⁸ |

Vi tager den mindste gyldige øvre fejlgrænse af V175’s samlede interval og den tidligere øvre fejl plus tiende celles øvre fejl. En finere opdeling skærper kun loftet i denne test. Der er ingen antagelse om uafhængige statistiske fejl. W51-M1 indgår ikke.

## Aktuel overlevering

Efterprøv V187 for Q052 ved række 4850. Afstem D₁₀ fra de to historikker, V186’s udgang, nabotider 4849 og 4851, H-enheder, V62-række 8 og elektronloft. Kontroller den grove grænse før den 16-delte grænse og afstem den særskilte tiende celle. Optag kun summens positive fortegn ved gyldige præmisser og D₁₀ > U₁₀. Stop ved første brist eller efter én begrundet afgørelse.

Opgaven i V186 stopper efter ét endepunkt. V188 skal vurdere det nye resultat. Ved et interval, der rummer nul, er fortegnet uafgjort. En påvist forkert præmis afviser den berørte udledning. Ingen ny simulering eller gentagelse af W51. Forventet leverance er én V188-post i den samlede journal med afgørelse og kildehenvisninger.

En direkte optisk eksport ved 810 mangler. Den tiende celle alene, hele den kontinuerte bane, begge realiserede maksima og den fulde sammenligning med Q051 står åbne. Ingen astronomiske observationer indgår.

## ChatGPT-setupvurdering for næste trin

Lokal Python 3.12.16, Linux x86_64, GMP, MPFR 4.2.1 og eksakte brøker var tilstrækkelige. Brug samme miljø med en separat kontrol af start, fortegn og optimering. Et præcist modelniveau er ikke observerbart. Reproduktionspakken bygger det lokale bibliotek uden netværk. Ved manglende afhængigheder kan den rene brøkkontrol læse certifikatet, men den erstatter ikke rategenkørslen. Ved uoverensstemmelse isoleres første berørte præmis før mere beregning.

## Samlet journal, point og udgivelsesstatus

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V187.md viderefører hele V186 byte for byte. Hændelsen LOCAL-Q052-V187-TENTH-PREFIX-SOURCE-UPPER følger Q052-ACTIVITY-V186-NINTH-SIGN-INTAKE. RUN POINTS 42, TOTAL POINTS 19.446, CYCLE PROGRESS 446/1000, næste tærskel 20.000, afstand 554. Skønnet omfatter 8 for input og naboer, 20 for rate- og kontaktkontrol og 14 for optiske grænser og genkørsel. Saldoen er afstemt. Genleverede filer giver ingen ekstra point.

Den faglige milepæl Q052-SCI-V187-TENTH-SIGN udløser Q052-V187-TENTH-SIGN-PUBLIC-R1. Ingen pointtærskel blev passeret. Q052_SOME_V187.zip er klargjort, og hele teksten samt læringen er med i journalen. Intet er offentliggjort. Ingen GitHub-skrivning.

## Kilder, proveniens og kontrakt

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Q052_PRAEFIKSCERTIFIKAT_V187.json · SHA-256 29de4ee697c6fb85ed3c45b7411579d036057ba9872cae0cf1346de085be5eec. V186-opgaven fra GitHub main svarer til de lokale bytes. Den vedhæftede matematikmotor har samme SHA-256 som versionen i V186-kontrolgrundlaget. V36-eksporterne blev udtaget fra det hashbundne råarkiv. V186’s manifest, fem leverancer og journalpræfiks er afstemt. V187 er genkørt fra en ren udpakning med nybygget MPFR 4.2.1. Certifikatet er byte-identisk. Den særskilte kontrol efterprøver de optiske summer. Fælles kildeantagelser begrænser uafhængigheden. Filnavne, kildereferencer og SHA-256 er i Q052_OUTPUT_MANIFEST_V187.json. Lokal validering giver ingen ekstern godkendelse.
