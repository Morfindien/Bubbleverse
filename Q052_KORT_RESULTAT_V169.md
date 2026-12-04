# Q052 V169 · Hvor meget betyder tidsafstanden for Thomson-integralet?

**FORTSÆT · næste motor er Resultatindtag og routing 2.4.0 til V170.** På de 42 intervaller fra z = 810 til z ≈ 789,285 er tidsafstandenes samlede bidrag til forskellen L−R indesluttet mellem −7,1880 × 10⁻¹¹ og +1,43781 × 10⁻¹⁰ i optisk dybde. Hver af de to arkiverede opacitetskurver er fastholdt i sin normaliserede tidskoordinat.

| Beregnet bidrag | Absolut loft på ét interval | Absolut loft for enhver af de 42 summer fra z = 810 |
|---|---:|---:|
| L | 3,1151 × 10⁻⁸ | 5,8089 × 10⁻⁷ |
| R | 3,1143 × 10⁻⁸ | 5,8074 × 10⁻⁷ |
| L−R, fælles tidsfejl | 7,7940 × 10⁻¹² | 1,43781 × 10⁻¹⁰ |

Grænserne er afrundet udad og er dimensionsløse. Alle seks største øvre grænser forekommer ved række 4819. Alle signerede fejlintervaller indeholder nul. Tabellen gælder hele celler og summer til de gemte endepunkter. Den sidste signerede sum for L går fra −2,91458 × 10⁻⁷ til +5,80882 × 10⁻⁷ og for R fra −2,91386 × 10⁻⁷ til +5,80738 × 10⁻⁷.

## Metode og udførte kontroller

De to forløb har identiske tids- og rødforskydningsknuder. Ved det øverste interval brugte vi kun den del af den oprindelige kubik mellem η(810) og række 4860. Hver af de 84 middelrater blev bestemt med en eksakt rational stamfunktion og kontrolleret med Simpsons identitet for en kubik. Bernstein-koefficienterne viste positivitet på alle 84 stykker. De 82 hele stykker bestod også kontrollen med fuldcelleformlen. En opacitetsrate har enhed Mpc⁻¹ og dens andenafledte efter konform tid har enhed Mpc⁻³.

Med d som den signerede tidsfejl i Mpc og A som middelraten bliver bidraget dA. For forskellen bruger vi d(A_L−A_R). Vi summerede de signerede intervaller konservativt på tværs af celler. Ubrugte sammenhænge mellem cellerne kan gøre grænserne bredere. Det separate profilbidrag h_B★(A_native−A_B★), de fulde elektronforløb og begge realiserede suprema står åbne.

V168-auditten blev genkørt fra de arkiverede råfiler og genskabte evidensens kontrolobjekt. V167-tidscertifikatet blev genskabt byte for byte. Tre V168-filer blev verificeret mod den arkiverede GitHub-version. V169-reproduktion fra en frisk udpakning genskabte certifikatet byte for byte og kontrollerede produkterne, alle præfikssummer og maksimumsgrænserne separat med eksakt rationalregning. Ingen ny native simulering eller observation indgår.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

## Næste forskningshandling

Resultatindtag og routing 2.4.0 genkører pakken, kontrollerer de tre signerede sumintervaller og optager resultatet én gang. Derefter vælges én begrundet videre opgave ud fra de tilgængelige data for opacitetsprofilen. Stop efter indtagsbeslutningen og denne routing.

Udpak Q052_REPRODUKTION_V169.zip og kør `python verify_delivery.py` med aktive assertions. Certifikatets SHA-256 er `c32dcbc431b25d5714ee18a44eae1aba2ea4c35e4bbb1973138f5998aad06c78`. Lokal Python med heltal og brøker er tilstrækkelig. Pointskønnet er 68, samlet 18.394 og 606 fra 19.000. Den faglige milepæl udløste en SoMe-pakke. Filerne er klar til manuel upload til projektets rod. V169 er ikke publiceret på GitHub eller sociale medier i denne kørsel.

[Kontrolleret kildeversion](https://github.com/Morfindien/Bubbleverse/tree/dae4b1c90f5c2d8fb20ab3850501595230e75d1e)
