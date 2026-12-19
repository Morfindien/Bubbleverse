# BUBBLEVERSE — OVERLEVERING

**Q052 · V189 · Elleve hele intervaller**  
2026-12-19T03:31:27+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1

Den gemte parforskel i Thomson-optisk dybde ligger mindst **2,16012 × 10⁻¹⁰** over kildereferencen efter elleve hele intervaller. Det gælder ét fastlåst simulationspar fra første gemte punkt, række 4860 (z ≈ 809,6825), til række 4849 (z ≈ 804,21). Det kræver den samme tilladte ekspansionshistorie B★ og en matchet start ved z = 810. Resultatet afventer formelt indtag i V190.

| Status | Værdi |
|---|---|
| STATUS / TARGET_Q | FORTSÆTTER · Q052 |
| WORKFLOW_STATE | READY_FOR_HANDOFF |
| SCIENTIFIC_STATE / TECHNICAL_STATE | INCONCLUSIVE · PASS_CONDITIONAL_SCOPED |
| EVIDENCE_BOUNDARY | Q052 til og med V188 og den afgrænsede beregning i V189 |
| PROMPT_ID / PROMPT_VERSION | BUBBLEVERSE.MATHEMATICS 2.4.0 |
| Næste motor | BUBBLEVERSE.RESULT_INGESTION_ROUTING 2.4.0 · V190 |

## Afgjort og ny information

Vi sammenligner L (q = 10⁻⁶) og R (q = 0). D₁₁ er den gemte værdi af L−R ved række 4860 fratrukket værdien ved 4849. I₁₁ er integralet af kildeparrets rate fra lav til høj z over samme strækning. Beregningen gælder dimensionsløse forskelle i optisk dybde. En grænse er hverken et målepunkt eller et skøn over den mest sandsynlige værdi.

| Kontrol | Værdi |
|---|---:|
| D₁₁ fra V36 og summen i V175 | 3713526259 / 9007199254740992 |
| D₁₁ − gammelt samlet loft | ≈ −1,741199 × 10⁻⁹ |
| Reduktion af loftet for den nye celle | ≈ 1,957211 × 10⁻⁹ |
| V188’s loft plus grov ellevte celle, nedre afstand | > +1,18554 × 10⁻¹⁰ |
| V188’s loft plus 16 paneler, D₁₁ − I₁₁ | **[+2,16012 × 10⁻¹⁰, +1,81531 × 10⁻⁷]** |
| Ellevte celle alene, gemt minus reference | [−4,96139 × 10⁻¹⁰, +1,68193 × 10⁻⁸] |

D₁₁ ≈ 4,1228423553 × 10⁻⁷ og U₁₁ ≈ 4,1206822307 × 10⁻⁷. Det gamle loft var for bredt til at afgøre fortegnet. Med V188’s nedre afstand på ca. 0,712151 × 10⁻⁹ og den ellevte celles laveste tilladte bidrag på ca. −0,496139 × 10⁻⁹ er der en positiv rest. En lavere garanti end efter ti intervaller afgør ikke, om afstanden selv faldt. De eksakte tal ligger i certifikatet. De ti tidligere fortegn er bevaret. Grænserne i de to sidste rækker er afrundet udad.

## Beregning og begrundelse

1. **Koordinater og tid.** V36’s to CSV-filer har fælles z og η ved alle benyttede punkter. Vi verificerede rækkerne mod V66, V167, V173 og V175. For naboceller og målcelle bruges T = Δη_native − δ med V167’s signerede tidsfejl. Da det samme positive H vokser med z, giver naboernes harmoniske middelværdier Δz/T nedre og øvre grænse. Række 4848 bidrager alene som nabo. Omregningen fra Mpc⁻¹ til s⁻¹ med c/Mpc, inklusive udadrettet afrunding af konstanterne, giver H i [3,1467650, 3,1533189] × 10⁻¹⁴ s⁻¹.
2. **Elektroner.** V62-række 9 fortsætter række 8 i begge arme. Kun SWIFT er tilladt. Grenmarginerne, H, A og 1+DK er positive. Vi arver V75, V77 og V97’s kontaktforudsætninger via V188. Temperaturtesten giver J < 0,001816 < B = 0,01, og K_min·l² > P_max. Fire z-bånd og otte H-bånd giver K i [2163,0573, 2454,2621] pr. enhed u. En alternativ beregning på fem gange ni bokse med 32 hjørner pr. boks ligger indenfor. Den bruger de ækvivalente brøker med fælles positiv nævner og deler de atomare tabeller med hovedberegningen.
3. **Kontakt.** Lad h være højre arms ioniserede hydrogenfraktion, d = h_L − h_R, u = ln(811/(1+z)) og [a,b] den ellevte celles z-interval. Fra h′ ≥ −K_max h² fås h ≥ l = 0,003740346225 på cellen ved nedrunding. Brug V187’s eksakte udgang s₀ fra række 4850, som V188 optog betinget. Lad S = s₀ + 10⁻⁸ og h₊ være h’s øvre grænse. Ved d = −s bruges den arvede temperaturorden og escape-uligheden. Faktoren (1−h)/(1−h+s) annullerer fotoionisationsleddet i sammenligningen. Som i V181 fås følgende nedre grænse.

       M = (1−B)q − 2S − Sq/l − h₊S/(1−h₊)
       −d′ ≥ K_min l M (1−h₊)/(1−h₊+S) > β = 7,064 × 10⁻⁶
       s(z) = s₀ + β(b−z)/(1+b)

   Der gælder ds/du ≤ β, så d+s kan ikke passere op gennem nul. Ved indgangen kan der være lighed. Den strenge afledte ved kontakt dækker også det tilfælde. En særskilt produktgrænse over 16 h-bånd giver en hastighed over 7,40716 × 10⁻⁶. Udgangen er ca. 5,26751 × 10⁻⁸ < S < q/2.
4. **Optik.** Med den positive Thomson-konstant C fra V66 gælder r(z) ≤ C_max(1+z)²(q−s(z)). Højresiden vokser med z. Vi bevarer V188’s U₁₀ uændret. Først bruges højeste rate gange største varighed i den nye celle. Derefter begrænser vi hver delvarighed med V66 og deres sum med V167. Maksimum for den lempede opgave fås ved at give de højeste rater mest tilladt tid. En dual øvre grænse og en selvstændig summering fra den høje ende giver præcis samme brøk. Begge metoder deler fysik og tidsdata.

| Delintervaller | Øvre bidrag fra ellevte celle, cirka |
|---:|---:|
| 8 | 3,65429671 × 10⁻⁸ |
| 16, valgt som i V187 | 3,65363994 × 10⁻⁸ |
| 32, kontrol | 3,65330917 × 10⁻⁸ |

Vi tager den mindste gyldige øvre fejlgrænse af V175’s samlede interval og den tidligere øvre fejl plus ellevte celles øvre fejl. En finere opdeling skærper kun loftet i denne test. Der er ingen antagelse om uafhængige statistiske fejl. W51-M1 indgår ikke.

## Aktuel overlevering

Efterprøv V189 for Q052 ved række 4849. Afstem D₁₁ fra begge historikker, V187’s udgang optaget i V188, nabotider 4848 og 4850, H-enheder, V62-række 9 samt elektronloftet. Efterprøv først den grove grænse og dernæst de 16 delintervaller og den ellevte celle alene. Optag kun summens positive fortegn ved gyldige præmisser og D₁₁ > U₁₁. Stop ved første brist eller efter én begrundet afgørelse.

Opgaven i V188 stopper efter ét endepunkt. V190 skal vurdere det nye resultat. Ved et interval, der rummer nul, er fortegnet uafgjort. En påvist forkert præmis afviser den berørte udledning. Ingen ny simulering eller gentagelse af W51. Forventet leverance er én V190-post i den samlede journal med afgørelse og kildehenvisninger.

En direkte optisk eksport ved 810 mangler. Fortegnet for den ellevte celle alene, hele den kontinuerte bane, begge realiserede maksima og den fulde sammenligning med Q051 står åbne. Ingen astronomiske observationer indgår.

## ChatGPT-setupvurdering for næste trin

Lokal Python 3.12.16, Linux x86_64, GMP, MPFR 4.2.1 og eksakte brøker var tilstrækkelige. Brug samme miljø med en separat kontrol af start, fortegn og optimering. Et præcist modelniveau er ikke observerbart. Reproduktionspakken bygger det lokale bibliotek uden netværk. Ved manglende afhængigheder kan den rene brøkkontrol læse certifikatet, men den erstatter ikke rategenkørslen. Ved uoverensstemmelse isoleres første berørte præmis før mere beregning.

## Samlet journal, point og udgivelsesstatus

Q052_MATEMATIK_OG_SAMLET_JOURNAL_V189.md viderefører hele V188 byte for byte. Hændelsen LOCAL-Q052-V189-ELEVENTH-PREFIX-SOURCE-UPPER følger Q052-ACTIVITY-V188-TENTH-SIGN-INTAKE. RUN POINTS 40, TOTAL POINTS 19.522, CYCLE PROGRESS 522/1000, næste tærskel 20.000, afstand 478. Skønnet omfatter 7 for input og naboer, 18 for rate- og kontaktkontrol og 15 for optiske grænser og genkørsel. Saldoen er afstemt. Genleverede filer giver ingen ekstra point.

Den faglige milepæl Q052-SCI-V189-ELEVENTH-SIGN udløser Q052-V189-ELEVENTH-SIGN-PUBLIC-R1. Ingen pointtærskel blev passeret. Q052_SOME_V189.zip er klargjort, og hele teksten samt læringen er med i journalen. Intet er offentliggjort. Ingen GitHub-skrivning. Hændelses-ID Q052-ACTIVITY-V189-ELEVENTH-SIGN. Læring og manuskript findes i journalen under Q052-V189-ELEVENTH-SIGN-PUBLIC-R1 og i ZIP-filen med SHA-256 72e06aa695605d9893b3b3d5e7f32cde5585af79f3bb112a1f862efc9f92ff78. Ingen andre kendte pakker afventer levering.

## Kilder, proveniens og kontrakt

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Q052_PRAEFIKSCERTIFIKAT_V189.json · SHA-256 21720c63f8aab68bbab3452b9bc243563adb3658c102c66daaf96365f1b083de. V188-opgaven fra GitHub main svarer til de lokale bytes. Den vedhæftede matematikmotor har samme SHA-256 som versionen i V188-kontrolgrundlaget. V36-eksporterne følger fra V187’s verificerede reproduktionspakke via V188. V188’s manifest, fem leverancer og journalpræfiks er afstemt. V189 er genkørt fra en ren udpakning med nybygget MPFR 4.2.1. Certifikatet er byte-identisk. Den særskilte kontrol efterprøver de optiske summer. Fælles kildeantagelser begrænser uafhængigheden. Filnavne, kildereferencer og SHA-256 er i Q052_OUTPUT_MANIFEST_V189.json. Lokal validering giver ingen ekstern godkendelse.
