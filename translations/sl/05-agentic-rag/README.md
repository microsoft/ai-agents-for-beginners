[![Agentski RAG](../../../translated_images/sl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Agentski RAG

Ta lekcija ponuja celovit pregled agentskega generiranja z razširjanjem z iskanjem (agentski RAG), nastajajoče paradigme umetne inteligence, v kateri veliki jezikovni modeli (LLM-ji) samostojno načrtujejo svoje naslednje korake in hkrati pridobivajo informacije iz zunanjih virov. Za razliko od statičnih vzorcev iskanja in nato branja agentski RAG vključuje ponavljajoče se klice LLM-ja, prepletene s klici orodij ali funkcij ter strukturiranimi izhodi. Sistem ovrednoti rezultate, izboljša poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve.

## Uvod

Za [zvezek Python](./code_samples/05-python-agent-framework.ipynb)dokončajte [nastavitev zvezka Foundry](../00-course-setup/README.md#verify-your-setup). Njegova zbirka znanja je v pomnilniku: storitev, indeks ali ključ Azure AI Search niso potrebni.

V tej lekciji bomo obravnavali

- **Razumevanje agentskega RAG:**  Spoznajte nastajajočo paradigmo umetne inteligence, v kateri veliki jezikovni modeli (LLM-ji) samostojno načrtujejo svoje naslednje korake in hkrati pridobivajo informacije iz zunanjih virov podatkov.
- **Razumevanje iterativnega pristopa ustvarjalec–preverjevalec:** Razumite zanko ponavljajočih se klicev LLM-ja, prepletenih s klici orodij ali funkcij ter strukturiranimi izhodi, ki je namenjena izboljšanju pravilnosti in obravnavi nepravilno oblikovanih poizvedb.
- **Spoznavanje praktičnih uporab:** Prepoznajte okoliščine, v katerih se agentski RAG najbolje obnese, na primer okolja, kjer je najpomembnejša pravilnost, kompleksne interakcije z zbirkami podatkov in dolgotrajni poteki dela.

## Cilji učenja

Po končani lekciji boste znali/razumeti:

- **Razumevanje agentskega RAG:** Spoznajte nastajajočo paradigmo umetne inteligence, v kateri veliki jezikovni modeli (LLM-ji) samostojno načrtujejo svoje naslednje korake in hkrati pridobivajo informacije iz zunanjih virov podatkov.
- **Iterativni pristop ustvarjalec–preverjevalec:** Razumite koncept zanke ponavljajočih se klicev LLM-ja, prepletenih s klici orodij ali funkcij ter strukturiranimi izhodi, ki je namenjena izboljšanju pravilnosti in obravnavi nepravilno oblikovanih poizvedb.
- **Prevzemanje nadzora nad procesom sklepanja:** Razumite, kako lahko sistem prevzame nadzor nad svojim procesom sklepanja in sam odloča o pristopu k težavam, ne da bi se zanašal na vnaprej določene poti.
- **Potek dela:** Razumite, kako agentski model samostojno odloča o pridobivanju poročil o tržnih trendih, prepoznavanju podatkov o konkurentih, povezovanju notranjih prodajnih kazalnikov, sintezi ugotovitev in ocenjevanju strategije.
- **Iterativne zanke, integracija orodij in pomnilnik:** Spoznajte, kako se sistem zanaša na vzorec interakcije v zanki, pri čemer med koraki ohranja stanje in pomnilnik, da se izogne ponavljajočim se zankam in sprejema premišljene odločitve.
- **Obravnavanje načinov odpovedi in samopopravljanje:** Spoznajte zanesljive mehanizme samopopravljanja sistema, vključno s ponavljanjem in vnovičnim poizvedovanjem, uporabo diagnostičnih orodij ter možnostjo človeškega nadzora.
- **Meje avtonomije:** Razumite omejitve agentskega RAG, zlasti avtonomijo, omejeno na določeno področje, odvisnost od infrastrukture in upoštevanje varoval.
- **Praktični primeri uporabe in prednosti:** Prepoznajte okoliščine, v katerih se agentski RAG najbolje obnese, na primer okolja, kjer je najpomembnejša pravilnost, kompleksne interakcije z zbirkami podatkov in dolgotrajni poteki dela.
- **Upravljanje, preglednost in zaupanje:** Spoznajte pomen upravljanja in preglednosti, vključno z razložljivim sklepanjem, nadzorom pristranskosti in človeškim nadzorom.

## Kaj je agentski RAG?

Agentsko generiranje z razširjanjem z iskanjem (agentski RAG) je nastajajoča paradigma umetne inteligence, v kateri veliki jezikovni modeli (LLM-ji) samostojno načrtujejo svoje naslednje korake in hkrati pridobivajo informacije iz zunanjih virov. Za razliko od statičnih vzorcev iskanja in nato branja agentski RAG vključuje ponavljajoče se klice LLM-ja, prepletene s klici orodij ali funkcij ter strukturiranimi izhodi. Sistem ovrednoti rezultate, izboljša poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve. Ta iterativni pristop »ustvarjalec–preverjevalec« izboljšuje pravilnost, obravnava nepravilno oblikovane poizvedbe in zagotavlja visokokakovostne rezultate.

Sistem dejavno prevzema nadzor nad svojim procesom sklepanja: preoblikuje neuspele poizvedbe, izbira različne načine pridobivanja ter združuje več orodij, kot so vektorsko iskanje v Azure AI Search, zbirke podatkov SQL ali API-ji po meri, preden pripravi končni odgovor. Značilnost, ki agentski sistem razlikuje od drugih, je njegova zmožnost prevzemanja nadzora nad lastnim procesom sklepanja. Tradicionalne izvedbe RAG se zanašajo na vnaprej določene poti, agentski sistem pa samostojno določi zaporedje korakov glede na kakovost najdenih informacij.

## Opredelitev agentskega generiranja z razširjanjem z iskanjem (agentski RAG)

Agentsko generiranje z razširjanjem z iskanjem (agentski RAG) je nastajajoča paradigma na področju razvoja umetne inteligence, pri kateri LLM-ji ne pridobivajo le informacij iz zunanjih virov podatkov, temveč samostojno načrtujejo tudi svoje naslednje korake. Za razliko od statičnih vzorcev iskanja in nato branja ali skrbno skriptiranih zaporedij pozivov agentski RAG vključuje zanko ponavljajočih se klicev LLM-ja, prepletenih s klici orodij ali funkcij ter strukturiranimi izhodi. Sistem ob vsakem koraku ovrednoti pridobljene rezultate, se odloči, ali naj izboljša poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve.

Ta iterativni način delovanja po načelu »ustvarjalec–preverjevalec« je zasnovan za izboljšanje pravilnosti in obravnavo nepravilno oblikovanih poizvedb za strukturirane zbirke podatkov (npr. NL2SQL)ter zagotavljanje uravnoteženih in kakovostnih rezultatov. Sistem se pri tem ne zanaša zgolj na skrbno zasnovane verige pozivov, temveč dejavno prevzema nadzor nad svojim procesom sklepanja. Neuspele poizvedbe lahko preoblikuje, izbere druge načine pridobivanja in združi več orodij, kot so vektorsko iskanje v Azure AI Search, zbirke podatkov SQL ali API-ji po meri, preden pripravi končni odgovor. Tako odpade potreba po pretirano kompleksnih ogrodjih za orkestracijo. Namesto tega lahko razmeroma preprosta zanka »klic LLM-ja → uporaba orodja → klic LLM-ja → …« ustvari dovršene in dobro utemeljene rezultate.

![Osrednja zanka agentskega RAG](../../../translated_images/sl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Prevzemanje nadzora nad procesom sklepanja

Značilnost, zaradi katere je sistem »agentski«, je njegova zmožnost prevzemanja nadzora nad lastnim procesom sklepanja. Tradicionalne izvedbe RAG so pogosto odvisne od poti, ki jo ljudje vnaprej določijo za model: verige sklepanja, ki opredeli, kaj in kdaj je treba pridobiti.
Resnično agentski sistem pa se sam odloča, kako pristopiti k težavi. Ne izvaja zgolj skripta, temveč samostojno določa zaporedje korakov glede na kakovost najdenih informacij.
Če ga na primer prosimo, naj pripravi strategijo za lansiranje izdelka, se ne zanaša zgolj na poziv, ki podrobno določa celoten potek raziskovanja in sprejemanja odločitev. Agentski model se namesto tega samostojno odloči, da bo:

1. pridobil aktualna poročila o tržnih trendih z orodjem Bing Web Grounding
2. poiskal ustrezne podatke o konkurentih z orodjem Azure AI Search.
3.	povezal pretekle interne prodajne kazalnike z orodjem Azure SQL Database.
4. združil ugotovitve v smiselno strategijo, orkestrirano prek storitve Azure OpenAI Service.
5.	ovrednotil strategijo glede vrzeli ali neskladij ter po potrebi začel nov krog pridobivanja informacij.
O vseh teh korakih – izboljševanju poizvedb, izbiri virov in ponavljanju, dokler model ni »zadovoljen« z odgovorom – odloča model, ne pa človek, ki bi jih vnaprej skriptiral.

## Iterativne zanke, integracija orodij in pomnilnik

![Arhitektura integracije orodij](../../../translated_images/sl/tool-integration.0f569710b5c17c10.webp)

Agentski sistem se zanaša na vzorec interakcije v zanki:

- **Začetni klic:** Uporabnikov cilj (tj. uporabnikov poziv) se posreduje LLM-ju.
- **Priklic orodja:** Če model zazna manjkajoče informacije ali dvoumna navodila, izbere orodje ali način pridobivanja – na primer poizvedbo v vektorski zbirki podatkov (npr. hibridno iskanje v Azure AI Search po zasebnih podatkih) ali strukturiran klic SQL – za pridobitev dodatnega konteksta.
- **Ocenjevanje in izboljšave:** Po pregledu vrnjenih podatkov se model odloči, ali je informacij dovolj. Če jih ni, izboljša poizvedbo, poskusi z drugim orodjem ali prilagodi pristop.
- **Ponavljanje do zadovoljivega rezultata:** Cikel se nadaljuje, dokler model ne presodi, da ima dovolj jasnosti in dokazov za pripravo končnega, dobro utemeljenega odgovora.
- **Pomnilnik in stanje:** Ker sistem med koraki ohranja stanje in pomnilnik, se lahko spomni prejšnjih poskusov in njihovih izidov, se izogne ponavljajočim se zankam ter med nadaljevanjem sprejema bolj premišljene odločitve.

Sčasoma to ustvari občutek vse globljega razumevanja in modelu omogoči, da obvladuje kompleksne večstopenjske naloge, ne da bi moral človek nenehno posegati v delo ali preoblikovati poziv.

## Obravnavanje načinov odpovedi in samopopravljanje

Avtonomija agentskega RAG vključuje tudi zanesljive mehanizme samopopravljanja. Ko sistem zaide v slepo ulico – na primer pridobi nepomembne dokumente ali naleti na nepravilno oblikovane poizvedbe – lahko:

- **ponovi postopek in znova poizveduje:** Namesto da bi vrnil malo koristne odgovore, model poskusi nove strategije iskanja, preoblikuje poizvedbe v zbirkah podatkov ali pregleda alternativne nabore podatkov.
- **uporabi diagnostična orodja:** Sistem lahko prikliče dodatne funkcije, namenjene odpravljanju napak v korakih sklepanja ali preverjanju pravilnosti pridobljenih podatkov. Orodja, kot je Azure AI Tracing, bodo pomembna za zagotavljanje zanesljive opazljivosti in spremljanja.
- **se opre na človeški nadzor:** V primerih z velikimi posledicami ali ponavljajočimi se napakami lahko model označi negotovost in zaprosi za človeško usmeritev. Ko človek poda povratne informacije za popravek, jih lahko model upošteva v prihodnje.

Ta iterativni in dinamični pristop modelu omogoča nenehno izboljševanje, zato sistem ne deluje zgolj po načelu enkratnega poskusa, temveč se med sejo uči iz svojih napak.

![Mehanizem samopopravljanja](../../../translated_images/sl/self-correction.da87f3783b7f174b.webp)

## Meje avtonomije

Kljub avtonomiji pri izvajanju nalog agentski RAG ni enakovreden splošni umetni inteligenci. Njegove »agentske« zmogljivosti so omejene na orodja, vire podatkov in pravilnike, ki jih zagotovijo človeški razvijalci. Ne more si izmisliti lastnih orodij ali prestopiti postavljenih meja področja. Odlikuje pa se pri dinamičnem orkestriranju razpoložljivih virov.
Ključne razlike v primerjavi z naprednejšimi oblikami umetne inteligence so:

1. **Avtonomija, omejena na določeno področje:** Sistemi agentskega RAG so osredotočeni na doseganje uporabniško določenih ciljev znotraj znanega področja. Za izboljšanje rezultatov uporabljajo strategije, kot sta preoblikovanje poizvedb in izbira orodij.
2. **Odvisnost od infrastrukture:** Zmogljivosti sistema so odvisne od orodij in podatkov, ki jih vključijo razvijalci. Brez človeškega posredovanja teh meja ne more preseči.
3. **Upoštevanje varoval:** Etične smernice, pravila skladnosti in poslovni pravilniki ostajajo zelo pomembni. Svobodo agenta vedno omejujejo varnostni ukrepi in nadzorni mehanizmi (upajmo?)

## Praktični primeri uporabe in prednosti

Agentski RAG se najbolje obnese v primerih, ki zahtevajo iterativno izboljševanje in natančnost:

1. **Okolja, kjer je najpomembnejša pravilnost:** Pri preverjanju skladnosti, regulativnih analizah ali pravnih raziskavah lahko agentski model večkrat preveri dejstva, pregleda več virov in preoblikuje poizvedbe, dokler ne pripravi temeljito preverjenega odgovora.
2. **Kompleksne interakcije z zbirkami podatkov:** Pri delu s strukturiranimi podatki, kjer poizvedbe pogosto ne uspejo ali jih je treba prilagoditi, lahko sistem samostojno izboljšuje poizvedbe z uporabo Azure SQL ali Microsoft Fabric OneLake in tako zagotovi, da končno pridobljeni podatki ustrezajo uporabnikovemu namenu.
3. **Dolgotrajni poteki dela:** Daljše seje se lahko razvijajo, ko se pojavijo nove informacije. Agentski RAG lahko nenehno vključuje nove podatke in prilagaja strategije, ko izve več o obravnavani problematiki.

## Upravljanje, preglednost in zaupanje

Ko ti sistemi postajajo vse bolj samostojni pri sklepanju, sta upravljanje in preglednost ključnega pomena:

- **Razložljivo sklepanje:** Model lahko zagotovi revizijsko sled poizvedb, ki jih je izvedel, virov, ki jih je uporabil, in korakov sklepanja, ki so ga pripeljali do zaključka. Orodja, kot sta Azure AI Content Safety in Azure AI Tracing, / ter GenAIOps lahko pomagajo ohranjati preglednost in zmanjševati tveganja.
- **Nadzor pristranskosti in uravnoteženo pridobivanje:** Razvijalci lahko prilagodijo strategije pridobivanja, da zagotovijo upoštevanje uravnoteženih in reprezentativnih virov podatkov, ter redno pregledujejo rezultate za odkrivanje pristranskosti ali izkrivljenih vzorcev. Napredne organizacije s področja podatkovne znanosti lahko pri tem uporabijo modele po meri z orodjem Azure Machine Learning.
- **Človeški nadzor in skladnost:** Pri občutljivih nalogah je človeški pregled še vedno nujen. Agentski RAG pri odločitvah z velikimi posledicami ne nadomešča človeške presoje, temveč jo dopolnjuje s temeljiteje preverjenimi možnostmi.

Bistveno je uporabljati orodja, ki zagotavljajo jasen zapis dejanj. Brez njih je lahko odpravljanje napak v večstopenjskem procesu zelo težavno. Oglejte si naslednji primer zagona agenta pri podjetju Literal AI (podjetju, ki stoji za Chainlit) :

![Primer zagona agenta](../../../translated_images/sl/AgentRunExample.471a94bc40cbdc0c.webp)

## Zaključek

Agentski RAG predstavlja naraven razvoj načina, kako sistemi umetne inteligence obravnavajo kompleksne naloge, ki zahtevajo veliko podatkov. Z uporabo vzorca interakcije v zanki, samostojno izbiro orodij in izboljševanjem poizvedb, dokler ne doseže kakovostnega rezultata, sistem preseže statično sledenje pozivom in postane bolj prilagodljiv odločevalec, ki upošteva kontekst. Čeprav ga še vedno omejujejo infrastruktura in etične smernice, ki jih določijo ljudje, te agentske zmogljivosti omogočajo bogatejše, bolj dinamične in navsezadnje uporabnejše interakcije z umetno inteligenco tako za podjetja kot za končne uporabnike.

### Imate še vprašanja o agentskem RAG?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ter spoznajte druge udeležence, udeležite se uradnih ur in dobite odgovore na vprašanja o agentih umetne inteligence.

## Dodatni viri

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Izvedba generiranja z razširjanjem z iskanjem (RAG) s storitvijo Azure OpenAI Service: Naučite se uporabljati lastne podatke s storitvijo Azure OpenAI Service. Ta učni modul Microsoft Learn ponuja celovit vodnik za izvedbo RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vrednotenje in opazljivost v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Kaj je agentski RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentski RAG: popoln vodnik po generiranju z razširjanjem z iskanjem, ki temelji na agentih – novice s področja generiranja z razširjanjem z iskanjem</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentski RAG: izboljšajte svoj RAG s preoblikovanjem poizvedb in samopoizvedovanjem! Zbirka receptov za odprtokodno umetno inteligenco Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodajanje agentskih plasti v RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Prihodnost asistentov za znanje: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kako zgraditi agentske sisteme RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Uporaba storitve Microsoft Foundry Agent Service za razširitev zmogljivosti vaših agentov UI</a>

### Znanstveni članki

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iterativno izboljševanje s samopovratnimi informacijami</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: jezikovni agenti z verbalnim učenjem z okrepitvijo</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: veliki jezikovni modeli se lahko sami popravijo s kritičnim vrednotenjem ob uporabi orodij</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentsko generiranje z iskanjem podprte vsebine: pregled agentskega RAG</a>

## Preizkus delovanja tega agenta (Neobvezno)

Ko se naučite uvajati agente v [lekciji 16](../16-deploying-scalable-agents/README.md), lahko hitro preizkusite delovanje agenta iz te lekcije `TravelRAGAgent` — tako, da preverite, ali njegovi odgovori ostajajo utemeljeni v bazi znanja — z uporabo [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Oglejte si [`tests/README.md`](../tests/README.md) za navodila, kako ga zagnati.

## Prejšnja lekcija

[Načrtovalski vzorec za uporabo orodij](../04-tool-use/README.md)

## Naslednja lekcija

[Izdelava zaupanja vrednih agentov UI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->