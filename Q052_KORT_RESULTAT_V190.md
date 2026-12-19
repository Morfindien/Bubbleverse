# Q052 V190 · Resultatindtag af V189

**V189 optages betinget for summen af de elleve hele intervaller. Q052 er fortsat åben.** For det fastlåste simulationspar er den gemte ændring i forskellen i Thomson-optisk dybde mindst **2,16012 × 10⁻¹⁰** større end kildereferencens bidrag. Fortegnet for det ellevte interval alene er uafgjort.

| Størrelse | Dimensionsløst resultat |
|---|---:|
| D₁₁ fra de to historikker, eksakt | 3713526259 / 9007199254740992 |
| Gammelt loft, nedre afstand | ≈ −1,74120 × 10⁻⁹ |
| Uændret U₁₀ plus højeste rate gange tid i ellevte celle | D₁₁ − loft > +1,18554 × 10⁻¹⁰ |
| 16 delintervaller i ellevte celle | D₁₁ − I₁₁ ∈ [+2,16012 × 10⁻¹⁰, +1,81531 × 10⁻⁷] |
| Ellevte celle alene | [−4,96139 × 10⁻¹⁰, +1,68193 × 10⁻⁸] |

De to sidste intervaller er afrundet udad. Det tidligere negative nedre endepunkt betød, at grænsen var for bred til at afgøre fortegnet. Den nye grænse angiver en mindsteafstand. Den præcise afvigelse er stadig ukendt. En lavere garanti efter elleve intervaller viser ikke, at afstanden faldt.

## Hvad afgørelsen gælder

Begge arme bruger samme tilladte B★ og matchede tilstand ved z = 810. Sæt Pᵢ = τ_L,i − τ_R,i med q = 10⁻⁶ i L og 0 i R. D₁₁ = P₄₈₆₀ − P₄₈₄₉. Kildens positive integral I₁₁ løber fra z ≈ 804,21 til 809,6825. Der er elleve hele intervaller mellem de tolv gemte punkter. De elleve positive fortegn gælder summer fra samme start. De er indbyrdes afhængige.

Efter ti intervaller var den nedre afstand ca. 0,712151 × 10⁻⁹. Den ellevte celle kan højst reducere afstanden med ca. 0,496139 × 10⁻⁹. Selv i det tilfælde bliver mindst 0,216012 × 10⁻⁹ tilbage. Vi har anvendt de eksakte brøker i regnestykket.

## Kontrolspor

1. **Filer og afstamning.** Alle fire vedhæftninger, de seks poster i V189-manifestet og de otte registrerede input er kontrolleret. Alle 10.286.866 bytes i V188-journalen er uændrede. Begge CSV-historikker svarer byte for byte til V36. GitHub-filerne for V189-opgaven og kortresultatet matcher de lokale kopier. V189-manifestet blev verificeret lokalt. Sammenligningen på GitHub gælder main ved c677434070ca68b99a344f347069d80a1544ddd0.
2. **Tid og enheder.** Differensen af de to historikker ved enderne matcher summen af de elleve ændringer i V175. For række 4848, 4849 og 4850 er kildetiden i Mpc lig den gemte tidsafstand minus V167’s signerede fejl. V173, V175 og V66 har fælles z-knuder. Med samme positive H voksende i z begrænser naboernes harmoniske middelværdier Δz/T målcellen. Række 4848 bidrager kun til denne grænse. Efter omregning med c/Mpc fås H ∈ [3,1436545, 3,1502049] × 10⁻¹⁴ s⁻¹, afrundet udad.
3. **Elektronernes bidrag.** V62-række 9 fortsætter række 8 i begge arme med samme H og udelukkende SWIFT. Vi efterprøvede grenmargin, 1+DK, J < 0,01, K_min·l² > P_max og den overførte tilstand. V190 bruger 12 z-bånd og 13 H-bånd. I hver af de 156 bokse samles de positive tællere før division med den fælles positive nævner. Dette giver K i [2174,5007, 2441,5221] pr. enhed u, inden for V189’s [2163,0573, 2454,2621]. Den nye kontrol deler MPFR-tabeller og arvede fysiske præmisser med V189.
4. **Kontakt.** Lad h være højre arms ioniserede hydrogenfraktion, l = 0,003740346225 dens skærpede nedre grænse, h₊ den øvre grænse og B = 0,01. Lad s være underskuddet på kontaktfladen, S = s_ind + 10⁻⁸ og u = ln(811/(1+z)). Den alternative kontrol beholder det positive kvadratiske led fra (h−s)(h+q−s). Temperaturstraffen er højst Bq efter division med h. Da s(q−s) vokser på [0,S], hvor S < q/2, gælder ved kontakt

       M* = (1−B)q − 2S − S(q−S)/l − h₊S/(1−h₊)
       −(h_L−h_R)′ ≥ K_min l M* (1−h₊)/(1−h₊+S)
                       > 7,10148 × 10⁻⁶ > β = 7,064 × 10⁻⁶.

   Dermed gælder V189’s elektronloft også med denne kontrol. Den eksakte udgang fra V188 er videreført. Den alternative grænse bruges kun til kontrol.
5. **Integral.** Først blev den grove nedre grænse bekræftet. Derefter brugte vi den voksende kubiske rategrænse. Ved 16 paneler kan 14 paneler med højest rate fyldes til maksimal varighed, ét får resttiden ud over minimum og ét forbliver på minimum. Summen blev beregnet direkte med lukkede formler for summen af j, j² og j³. En dual øvre grænse ved skæringsraten giver samme eksakte brøk. Også 8 og 32 paneler matcher. Til afgørelsen anvendes de oprindelige 16. Den øvre fejlgrænse er det mindste af V175’s præfiksloft og V188’s øvre fejl plus ellevte celles øvre fejl.
6. **Genkørsel.** MPFR 4.2.1 genskabte V189’s certifikat byte for byte. Den særskilte integralkontrol bestod. V190’s kontrolprogram og præcise brøker findes i Q052_KONTROLGRUNDLAG_V190.zip. En ren udpakning med nybygget MPFR genskabte hele kontrolkvitteringen byte for byte. Dette er en numerisk efterprøvning på de samme data.

## Afgrænsning og næste skridt

En fuld valideret bane, de realiserede kontinuerte maksima for |Δxₑ| og |Δτₜ| og sammenligningen med Q051 mangler. Ved z = 810 findes ingen direkte eksporteret optisk dybde. Rekonstruktionen fra 810, W51-M1, Mikamis alternative vægtkontrol og observationsspørgsmålene står uden for afgørelsen. Den fælles reference, startens gyldighed og de tidligere elektronbeviser er fortsat forudsætninger. Ingen ny simulering eller observation indgår.

**V191 · Matematikmotor 2.4.0, forberedt.** Afgræns D₁₂−I₁₂ ved række 4848 fra den samme gemte start 4860. Viderefør V189’s udgang ved række 4849 gennem V62-række 10 i begge arme. Brug 4847 kun som ny nabo. Efterprøv tid, H, temperatur, kontakt og positiv optisk integration. Bevar de elleve optagne fortegn. Test først om det arvede U₁₁ giver plads til en positiv samlet nedre grænse. Hvis grænsen stadig omfatter nul, identificér det første begrænsende led og kvantificér det resterende gab. Tildel kun et fortegn til intervallet alene, hvis det bevises særskilt. Med V175’s gamle loft kræves en reduktion, som er strengt større end ca. 2,46227 × 10⁻⁹. Den eksakte tærskel i opgavefilen følger af U₁₁ plus det gamle loft for næste interval minus den gemte sum. Det er en ny test ved række 4848, hvor vi hidtil kun har brugt tidsdata som nabogrænse. Et interval, der rummer nul, giver ingen afgørelse om fortegnet. V191 er ikke kørt.

## Sagsregistrering

2026-12-19T10:44:53+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1  
Q052-V190-INGEST-21720c63f8aab68bbab3452b9bc243563adb3658c102c66daaf96365f1b083de

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Saldoen stiger fra 19.522 med 36 skønnede aktivitetspoint til 19.558. Der mangler 442 til 20.000. V189’s SoMe-pakke og læring er kontrolleret i journalen. Bekræftelsen gentager det samme faglige resultat, så der er ingen ny udgivelsespakke. GitHub er kun læst.
