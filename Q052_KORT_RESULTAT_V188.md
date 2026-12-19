# Q052 V188 · Resultatindtag af V187

**V187 optages betinget for summen af de ti hele intervaller. Q052 er fortsat åben.** For det fastlåste simulationspar er den gemte ændring i forskellen i Thomson-optisk dybde mindst **7,12151 × 10⁻¹⁰** større end kildereferencens bidrag. Fortegnet for det tiende interval alene er uafgjort.

| Størrelse | Dimensionsløst resultat |
|---|---:|
| D₁₀ fra de to historikker, eksakt | 27111235613 / 72057594037927936 |
| Gammelt loft, nedre afstand | ≈ −1,07639 × 10⁻⁹ |
| Uændret U₉ plus højeste rate gange tid i tiende celle | D₁₀ − loft > +6,13657 × 10⁻¹⁰ |
| 16 delintervaller i tiende celle | D₁₀ − I₁₀ ∈ [+7,12151 × 10⁻¹⁰, +1,64712 × 10⁻⁷] |
| Tiende celle alene | [−4,48550 × 10⁻¹⁰, +1,70403 × 10⁻⁸] |

De to sidste intervaller er afrundet udad. Det tidligere negative nedre endepunkt betød, at grænsen var for bred til at afgøre fortegnet. Den nye grænse angiver en mindsteafstand. Den præcise afvigelse er stadig ukendt.

## Hvad afgørelsen gælder

Begge arme bruger samme tilladte B★ og matchede tilstand ved z = 810. Sæt Pᵢ = τ_L,i − τ_R,i med q = 10⁻⁶ i L og 0 i R. D₁₀ = P₄₈₆₀ − P₄₈₅₀. Kildens positive integral I₁₀ løber fra z ≈ 804,7075 til 809,6825. Der er ti hele intervaller mellem de elleve gemte punkter. De ti positive fortegn gælder summer fra samme start. De er indbyrdes afhængige.

Efter ni intervaller var den nedre afstand ca. 1,160701 × 10⁻⁹. Den tiende celle kan højst reducere afstanden med ca. 0,448550 × 10⁻⁹. Selv i det tilfælde bliver mindst 0,712151 × 10⁻⁹ tilbage. Vi har anvendt de eksakte brøker i regnestykket.

## Kontrolspor

1. **Filer og afstamning.** Alle fire vedhæftninger, de seks poster i V187-manifestet og de otte registrerede input er kontrolleret. V186’s første 10.263.709 journalbytes er uændrede. Begge CSV-historikker svarer byte for byte til V36. GitHub-filerne for V187-opgaven og kortresultatet matcher de lokale kopier. V187-manifestet blev verificeret lokalt.
2. **Tid og enheder.** Differensen af de to historikker ved enderne matcher summen af de ti ændringer i V175. For række 4849, 4850 og 4851 er kildetiden i Mpc lig den gemte tidsafstand minus V167’s signerede fejl. V173, V175 og V66 har fælles z-knuder. Med samme positive H voksende i z begrænser naboernes harmoniske middelværdier Δz/T målcellen. Række 4849 bidrager kun til denne grænse. Efter omregning med c/Mpc fås H ∈ [3,1467650, 3,1533187] × 10⁻¹⁴ s⁻¹, afrundet udad.
3. **Elektronernes bidrag.** V62-række 8 fortsætter række 7 i begge arme med samme H og udelukkende SWIFT. Vi efterprøvede grenmargin, 1+DK, J < 0,01, K_min·l² > P_max og den overførte tilstand. V188 bruger 12 z-bånd og 13 H-bånd. I hver af de 156 bokse samles de positive tællere før division med den fælles positive nævner. Dette giver K i [2170,3124, 2434,9332] pr. enhed u, inden for V187’s [2158,8652, 2447,6786]. Den nye kontrol deler MPFR-tabeller og arvede fysiske præmisser med V187.
4. **Kontakt.** Lad h være højre arms ioniserede hydrogenfraktion, l = 0,003761681522 dens skærpede nedre grænse, h₊ den øvre grænse og B = 0,01. Lad s være underskuddet på kontaktfladen, S = s_ind + 10⁻⁸ og u = ln(811/(1+z)). Den alternative kontrol beholder det positive kvadratiske led fra (h−s)(h+q−s). Temperaturstraffen er højst Bq efter division med h. Da s(q−s) vokser på [0,S], hvor S < q/2, gælder ved kontakt

       M* = (1−B)q − 2S − S(q−S)/l − h₊S/(1−h₊)
       −(h_L−h_R)′ ≥ K_min l M* (1−h₊)/(1−h₊+S)
                       > 7,20054 × 10⁻⁶ > β = 7,162 × 10⁻⁶.

   Dermed gælder V187’s elektronloft også med denne kontrol. Den eksakte udgang fra V186 er videreført. Den alternative grænse bruges kun til kontrol.
5. **Integral.** Først blev den grove nedre grænse bekræftet. Derefter brugte vi den voksende kubiske rategrænse. Ved 16 paneler kan 14 paneler med højest rate fyldes til maksimal varighed, ét får resttiden ud over minimum og ét forbliver på minimum. Summen blev beregnet direkte med lukkede formler for summen af j, j² og j³. En dual øvre grænse ved skæringsraten giver samme eksakte brøk. Også 8 og 32 paneler matcher. Til afgørelsen anvendes de oprindelige 16. Den øvre fejlgrænse er det mindste af V175’s præfiksloft og V186’s øvre fejl plus tiende celles øvre fejl.
6. **Genkørsel.** MPFR 4.2.1 genskabte V187’s certifikat byte for byte. Den særskilte integralkontrol bestod. V188’s kontrolprogram og præcise brøker findes i Q052_KONTROLGRUNDLAG_V188.zip. Dette er en numerisk efterprøvning på de samme data.

## Afgrænsning og næste skridt

En fuld valideret bane, de realiserede kontinuerte maksima for |Δxₑ| og |Δτₜ| og sammenligningen med Q051 mangler. Ved z = 810 findes ingen direkte eksporteret optisk dybde. Rekonstruktionen fra 810, W51-M1, Mikamis alternative vægtkontrol og observationsspørgsmålene står uden for afgørelsen. Den fælles reference, startens gyldighed og de tidligere elektronbeviser er fortsat forudsætninger. Ingen ny simulering eller observation indgår.

**V189 · Matematikmotor 2.4.0, forberedt.** Afgræns D₁₁−I₁₁ ved række 4849 fra den samme gemte start 4860. Viderefør V187’s udgang ved række 4850 gennem V62-række 9 i begge arme. Brug 4848 kun som ny nabo. Efterprøv tid, H, temperatur, kontakt og positiv optisk integration. Bevar de ti optagne fortegn. Ved manglende fortegn angives restgabet og første begrænsende led. Med V175’s gamle loft kræves en reduktion, som er strengt større end ca. 1,74120 × 10⁻⁹. Den eksakte tærskel i opgavefilen er beregnet ud fra de eksisterende input. V189 er ikke kørt.

## Sagsregistrering

2026-12-19T03:22:24+01:00 · LOCAL-Q052-NATIVE-REALIZATION-CERTIFICATION-V1  
Q052-V188-INGEST-29de4ee697c6fb85ed3c45b7411579d036057ba9872cae0cf1346de085be5eec

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Saldoen stiger fra 19.446 med 36 skønnede aktivitetspoint til 19.482. Der mangler 518 til 20.000. V187’s SoMe-pakke og læring er kontrolleret i journalen. Bekræftelsen gentager det samme faglige resultat, så der er ingen ny udgivelsespakke. GitHub er kun læst.
