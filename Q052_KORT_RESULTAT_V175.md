# Q052 V175 · Hvad står der i den eksporterede optiske historik?

**FORTSÆT · næste motor er Resultatindtag og routing 2.4.0 til V176.** For det fastlåste par L−R af simulationer ændrede forskellen mellem eksporten og det ideelle kurveintegral ingen fortegnsklassifikation på de 41 hele intervaller eller deres summer fra den højeste gemte knude.

| Størrelse, dimensionsløs Thomson-optisk dybde | Resultat |
|---|---:|
| Største absolutte forskel mellem eksport og ideal på én celle | < 1,092 × 10⁻¹⁷ ved række 4854 |
| Største absolutte forskel mellem eksport og ideal i en sum fra startknuden | < 3,828 × 10⁻¹⁷ ved række 4825 |
| Eksport minus kildereference på første hele celle, række 4859 | [+2,070 × 10⁻⁹, +3,076 × 10⁻⁹] |
| Eksport minus kildereference efter alle 41 celler | [−1,667 × 10⁻⁷, +6,034 × 10⁻⁷] |

De to øverste rækker sammenligner eksporterede endepunktsforskelle med eksakt integration af de lagrede kubiske kurver. De to nederste inddrager også usikkerheden i den kildebaserede reference. Den signerede eksportkorrektion for hele blokken er cirka +3,626 × 10⁻¹⁷. Det eksakte rationale tal står i certifikatet.

Én enkeltcelle er sikkert positiv, og 40 indeholder nul. De første fire summer er sikkert positive, og de sidste 37 indeholder nul. Alle fortegn er kontrolleret mod idealet ved samme startknude. Det faktiske maksimum af den absolutte eksportfejl mod kildereferencen er indesluttet i [2,070 × 10⁻⁹, 1,905 × 10⁻⁸] for enkeltceller og [2,070 × 10⁻⁹, 6,034 × 10⁻⁷] for summerne. Række 4859 giver de nedre grænser, og række 4857 og 4819 giver de øvre. Selve maksimumstedet mod referencen er uafgjort.

## Afgrænsning og metode

Den diagnostiske wrappers kolonne cumulative_tau_T er akkumuleret fra z=0. For hvert interval trækkes værdien ved lavere z fra værdien ved højere z i hver arm, hvorefter R trækkes fra L. CSV-felterne er læst tilbage som binary64, og alle efterfølgende differenser er beregnet som eksakte brøker. D er den eksporterede parforskel, N det ideelle parintegral fra V173 og I* det tilsvarende kildeintegral. Den signerede korrektion er D−N. Fejlen mod referencen findes direkte som D−I* og ved at forskyde V173’s indhylling med D−N. Begge veje indgår i kontrollen.

Summen begynder ved række 4860, z≈809,6825, og slutter ved række 4819, z≈789,285. V173’s første, beskårne celle fra z=810 falder uden for den direkte eksportsammenligning. Hver af de 41 nye summer er afstemt eksakt mod de fire eksporterede endepunktsværdier. Certifikatet indeholder korrektioner, eksakte intervaller og udadrettede decimaler for hver celle og sum.

Resultatet gælder den samme antagne baggrund B★ og det matchede startpar. Hele Q052’s kontinuerte elektron- og Thomson-maksima og deres Q051-sammenligning er åbne. Ingen ny native simulering eller observation.

## Reproduktion og næste afgørelse

De fem tekst- og JSON-filer fra V174 matcher fem GitHub-blobs. Handoff, manifest, historikpakke, seks råfilhashes, armfortegn og de fælles koordinater er kontrolleret. En frisk udpakning genskabte V173 og V175 byte for byte. Udpak Q052_REPRODUKTION_V175.zip og kør `python -I verify_delivery.py`. V175-certifikatets SHA-256 er `5e550511917751ae86498ed74d073eb34863f5bfbe44aeedf396f0d2ede9c40e`.

V176 skal genkøre certifikatet, afstemme de to eksakte maksimumskorrektioner og registrere resultatet én gang. Derefter vælges én begrundet opgave ud fra den resterende kildeusikkerhed eller den manglende eksport ved ankeret.

## Oprindeligt spørgsmål

Under the pinned hillipop-ede_n3 source/configuration, the same fixed admitted common background and matched validated z=810 start state used by Q051, does the actual native CLASS/P6 low-z implementation produce q=xHeII=10^-6 versus q=0 electron-fraction and Thomson-optical-depth histories that are reproducible, trajectory-consistent with the literal source-real dynamics, and contained within Q051's uniform analytic bounds; and what are the realized sup|Delta x_e| and sup|Delta tau_T| with a validated numerical error certificate?

Arbejdsskønnet er 61 point, samlet 18.727 og 273 til 19.000. Den faglige milepæl udløste en SoMe-pakke. Filerne er klar til manuel GitHub-upload. [Anvendt projektversion](https://github.com/Morfindien/Bubbleverse/tree/d44d24bd920c185f2ecc90619cbf2dbf49bc6d87)
