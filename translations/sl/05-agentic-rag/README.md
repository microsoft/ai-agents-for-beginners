[![Agentski RAG](../../../translated_images/sl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Agentski RAG

Ta lekcija ponuja celovit pregled agentnega ustvarjanja z razširjanjem informacij (Agentic Retrieval-Augmented Generation, Agentic RAG), novega paradigmskega pristopa v umetni inteligenci, pri katerem veliki jezikovni modeli (LLM) samostojno načrtujejo naslednje korake, medtem ko črpajo informacije iz zunanjih virov. V nasprotju s statičnimi vzorci pridobivanja in nato branja agentni RAG vključuje ponavljajoče se klice LLM, prepletene s klici orodij ali funkcij in strukturiranimi izhodi. Sistem ovrednoti rezultate, izboljša poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve.

## Uvod

Za [zvezek Python](./code_samples/05-python-agent-framework.ipynb) dokončajte [nastavitev zvezka Foundry](../00-course-setup/README.md#verify-your-setup). Njegova zbirka znanja je v pomnilniku: storitev, indeks ali ključ Azure AI Search niso potrebni.

V tej lekciji bomo obravnavali

- **Razumevanje agentnega RAG:** Spoznajte novi paradigmski pristop v umetni inteligenci, pri katerem veliki jezikovni modeli (LLM) samostojno načrtujejo naslednje korake, medtem ko črpajo informacije iz zunanjih podatkovnih virov.
- **Razumevanje iterativnega sloga ustvarjalec-preverjevalec:** Spoznajte zanko ponavljajočih se klicev LLM, prepletenih s klici orodij ali funkcij in strukturiranimi izhodi, zasnovano za izboljšanje pravilnosti in obravnavo nepravilno oblikovanih poizvedb.
- **Raziskovanje praktičnih uporab:** Prepoznajte scenarije, v katerih agentni RAG blesti, na primer okolja, kjer je najpomembnejša pravilnost, zapletene interakcije z zbirkami podatkov in razširjeni poteki dela.

## Cilji učenja

Po zaključku te lekcije boste znali oziroma razumeli:

- **Razumevanje agentnega RAG:** Spoznajte novi paradigmski pristop v umetni inteligenci, pri katerem veliki jezikovni modeli (LLM) samostojno načrtujejo naslednje korake, medtem ko črpajo informacije iz zunanjih podatkovnih virov.
- **Iterativni slog ustvarjalec-preverjevalec:** Razumite koncept zanke ponavljajočih se klicev LLM, prepletenih s klici orodij ali funkcij in strukturiranimi izhodi, zasnovane za izboljšanje pravilnosti in obravnavo nepravilno oblikovanih poizvedb.
- **Prevzemanje odgovornosti za proces sklepanja:** Razumite, kako lahko sistem prevzame odgovornost za svoj proces sklepanja in se odloča, kako pristopiti k težavam, ne da bi se zanašal na vnaprej določene poti.
- **Potek dela:** Razumite, kako agentni model samostojno odloča o pridobivanju poročil o tržnih trendih, prepoznavanju podatkov o konkurentih, povezovanju internih prodajnih kazalnikov, sintezi ugotovitev in ocenjevanju strategije.
- **Iterativne zanke, integracija orodij in pomnilnik:** Spoznajte, kako se sistem zanaša na vzorec interakcije v zanki ter med koraki ohranja stanje in pomnilnik, da prepreči ponavljajoče se zanke in sprejema premišljene odločitve.
- **Obravnavanje načinov odpovedi in samopopravljanje:** Raziščite zanesljive mehanizme samopopravljanja sistema, vključno s ponavljanjem in ponovnim poizvedovanjem, uporabo diagnostičnih orodij ter možnostjo, da nadzor prevzame človek.
- **Meje samostojnega delovanja:** Razumite omejitve agentnega RAG s poudarkom na avtonomiji, omejeni na določeno domeno, odvisnosti od infrastrukture in spoštovanju varoval.
- **Praktični primeri uporabe in vrednost:** Prepoznajte scenarije, v katerih agentni RAG blesti, na primer okolja, kjer je najpomembnejša pravilnost, zapletene interakcije z zbirkami podatkov in razširjeni poteki dela.
- **Upravljanje, preglednost in zaupanje:** Spoznajte pomen upravljanja in preglednosti, vključno z razložljivim sklepanjem, nadzorom pristranskosti in človeškim nadzorom.

## Kaj je agentni RAG?

Agentno ustvarjanje z razširjanjem informacij (Agentic Retrieval-Augmented Generation, Agentic RAG) je novi paradigmski pristop v umetni inteligenci, pri katerem veliki jezikovni modeli (LLM) samostojno načrtujejo naslednje korake, medtem ko črpajo informacije iz zunanjih virov. V nasprotju s statičnimi vzorci pridobivanja in nato branja agentni RAG vključuje ponavljajoče se klice LLM, prepletene s klici orodij ali funkcij in strukturiranimi izhodi. Sistem ovrednoti rezultate, izboljša poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve. Ta iterativni slog »ustvarjalec-preverjevalec« izboljšuje pravilnost, obravnava nepravilno oblikovane poizvedbe in zagotavlja visokokakovostne rezultate.

Sistem dejavno prevzema odgovornost za svoj proces sklepanja, preoblikuje neuspešne poizvedbe, izbira druge načine pridobivanja in povezuje več orodij, kot so vektorsko iskanje v Azure AI Search, zbirke podatkov SQL ali API-ji po meri, preden oblikuje končni odgovor. Posebna značilnost agentnega sistema je njegova zmožnost, da prevzame odgovornost za svoj proces sklepanja. Tradicionalne izvedbe RAG se zanašajo na vnaprej določene poti, agentni sistem pa samostojno določi zaporedje korakov glede na kakovost najdenih informacij.

## Opredelitev agentnega ustvarjanja z razširjanjem informacij (Agentic RAG)

Agentno ustvarjanje z razširjanjem informacij (Agentic Retrieval-Augmented Generation, Agentic RAG) je novi paradigmski pristop v razvoju umetne inteligence, pri katerem LLM ne pridobivajo zgolj informacij iz zunanjih podatkovnih virov, temveč tudi samostojno načrtujejo naslednje korake. V nasprotju s statičnimi vzorci pridobivanja in nato branja ali skrbno skriptiranimi zaporedji pozivov agentni RAG vključuje zanko ponavljajočih se klicev LLM, prepletenih s klici orodij ali funkcij in strukturiranimi izhodi. Sistem na vsakem koraku ovrednoti pridobljene rezultate, se odloči, ali bo izboljšal poizvedbe, po potrebi prikliče dodatna orodja in ponavlja ta cikel, dokler ne doseže zadovoljive rešitve.

Ta iterativni način delovanja po slogu »ustvarjalec-preverjevalec« je zasnovan za izboljšanje pravilnosti, obravnavo nepravilno oblikovanih poizvedb do strukturiranih zbirk podatkov (npr. NL2SQL) ter zagotavljanje uravnoteženih in visokokakovostnih rezultatov. Namesto da bi se sistem zanašal zgolj na skrbno zasnovane verige pozivov, dejavno prevzema odgovornost za svoj proces sklepanja. Lahko preoblikuje neuspešne poizvedbe, izbere druge načine pridobivanja in poveže več orodij, kot so vektorsko iskanje v Azure AI Search, zbirke podatkov SQL ali API-ji po meri, preden oblikuje končni odgovor. S tem odpravi potrebo po pretirano zapletenih ogrodjih za orkestracijo. Namesto tega lahko razmeroma preprosta zanka »klic LLM → uporaba orodja → klic LLM → …« ustvari dovršene in dobro utemeljene rezultate.

![Osnovna zanka agentnega RAG](../../../translated_images/sl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Prevzemanje odgovornosti za proces sklepanja

Posebna značilnost, zaradi katere je sistem »agentni«, je njegova zmožnost, da prevzame odgovornost za svoj proces sklepanja. Tradicionalne izvedbe RAG so pogosto odvisne od tega, da ljudje vnaprej določijo pot za model: verigo misli, ki opredeli, kaj in kdaj naj pridobi.
Ko pa je sistem resnično agentni, sam določi, kako pristopiti k težavi. Ne izvaja zgolj skripta, temveč samostojno določa zaporedje korakov glede na kakovost najdenih informacij.
Če ga na primer prosimo, naj pripravi strategijo za lansiranje izdelka, se ne zanaša zgolj na poziv, ki podrobno določa celoten potek raziskovanja in odločanja. Agentni model se namesto tega samostojno odloči, da bo:

1. Z orodjem Bing Web Grounding pridobil aktualna poročila o tržnih trendih
2. Z orodjem Azure AI Search poiskal ustrezne podatke o konkurentih.
3.	Povezal zgodovinske interne prodajne kazalnike z uporabo Azure SQL Database.
4. Ugotovitve združil v usklajeno strategijo, orkestrirano prek Azure OpenAI Service.
5.	Ocenil strategijo glede vrzeli ali neskladnosti ter po potrebi sprožil nov krog pridobivanja.
O vseh teh korakih — izboljševanju poizvedb, izbiri virov in ponavljanju, dokler odgovor ni »dovolj dober« — odloča model, namesto da bi jih vnaprej skriptiral človek.

## Iterativne zanke, integracija orodij in pomnilnik

![Arhitektura integracije orodij](../../../translated_images/sl/tool-integration.0f569710b5c17c10.webp)

Agentni sistem se zanaša na vzorec interakcije v zanki:

- **Začetni klic:** Cilj uporabnika (tj. uporabniški poziv) se posreduje LLM.
- **Priklic orodja:** Če model zazna manjkajoče informacije ali dvoumna navodila, izbere orodje ali način pridobivanja — na primer poizvedbo v vektorsko zbirko podatkov (npr. hibridno iskanje Azure AI Search po zasebnih podatkih) ali strukturiran klic SQL — da zbere več konteksta.
- **Ocenjevanje in izboljševanje:** Ko pregleda vrnjene podatke, se model odloči, ali informacije zadostujejo. Če ne, izboljša poizvedbo, poskusi z drugim orodjem ali prilagodi svoj pristop.
- **Ponavljanje do zadovoljivega rezultata:** Cikel se nadaljuje, dokler model ne presodi, da ima dovolj jasnosti in dokazov za pripravo končnega, dobro utemeljenega odgovora.
- **Pomnilnik in stanje:** Ker sistem med koraki ohranja stanje in pomnilnik, se lahko spomni prejšnjih poskusov in njihovih rezultatov, s čimer se izogne ponavljajočim se zankam ter med nadaljevanjem sprejema bolj premišljene odločitve.

Sčasoma to ustvari občutek razvijajočega se razumevanja, ki modelu omogoča obvladovanje zapletenih večstopenjskih nalog, ne da bi moral človek nenehno posegati v delo ali spreminjati poziv.

## Obravnavanje načinov odpovedi in samopopravljanje

Avtonomija agentnega RAG vključuje tudi zanesljive mehanizme samopopravljanja. Ko sistem zaide v slepo ulico — na primer pridobi nepomembne dokumente ali naleti na nepravilno oblikovane poizvedbe — lahko:

- **Ponavlja in znova poizveduje:** Namesto da bi vrnil malo uporabne odgovore, model poskuša z novimi iskalnimi strategijami, preoblikuje poizvedbe v zbirke podatkov ali pregleda alternativne nabore podatkov.
- **Uporablja diagnostična orodja:** Sistem lahko prikliče dodatne funkcije, zasnovane tako, da mu pomagajo odpravljati napake v korakih sklepanja ali potrditi pravilnost pridobljenih podatkov. Orodja, kot je Azure AI Tracing, bodo pomembna za zagotavljanje zanesljive opazljivosti in spremljanja.
- **Prepušča nadzor človeku:** V zelo pomembnih primerih ali ob ponavljajočih se neuspehih lahko model označi negotovost in zaprosi za človeško usmeritev. Ko človek poda povratne informacije za odpravo težave, jih lahko model upošteva tudi v prihodnje.

Ta iterativni in dinamični pristop modelu omogoča nenehno izboljševanje ter zagotavlja, da ne gre zgolj za sistem, ki deluje z enim samim poskusom, temveč za sistem, ki se med posamezno sejo uči iz svojih napak.

![Mehanizem samopopravljanja](../../../translated_images/sl/self-correction.da87f3783b7f174b.webp)

## Meje samostojnega delovanja

Kljub svoji avtonomiji znotraj posamezne naloge agentni RAG ni enakovreden splošni umetni inteligenci. Njegove »agentne« zmožnosti so omejene na orodja, podatkovne vire in pravilnike, ki jih zagotovijo človeški razvijalci. Ne more si izmisliti lastnih orodij ali prestopiti meja določene domene. Odlikuje pa se pri dinamični orkestraciji razpoložljivih virov.
Ključne razlike v primerjavi z naprednejšimi oblikami umetne inteligence vključujejo:

1. **Avtonomija, omejena na določeno domeno:** Sistemi agentnega RAG so osredotočeni na doseganje ciljev, ki jih določi uporabnik, znotraj znane domene, pri čemer uporabljajo strategije, kot sta preoblikovanje poizvedb ali izbira orodij, da izboljšajo rezultate.
2. **Odvisnost od infrastrukture:** Zmožnosti sistema so odvisne od orodij in podatkov, ki jih vključijo razvijalci. Brez človeškega posredovanja ne more preseči teh omejitev.
3. **Spoštovanje varoval:** Etične smernice, pravila skladnosti in poslovni pravilniki ostajajo zelo pomembni. Svobodo agenta vedno omejujejo varnostni ukrepi in mehanizmi nadzora (upajmo?)

## Praktični primeri uporabe in vrednost

Agentni RAG blesti v scenarijih, ki zahtevajo iterativno izboljševanje in natančnost:

1. **Okolja, kjer je najpomembnejša pravilnost:** Pri preverjanju skladnosti, regulativni analizi ali pravnem raziskovanju lahko agentni model večkrat preveri dejstva, se posvetuje z več viri in preoblikuje poizvedbe, dokler ne pripravi temeljito preverjenega odgovora.
2. **Zapletene interakcije z zbirkami podatkov:** Pri delu s strukturiranimi podatki, kjer poizvedbe pogosto ne uspejo ali jih je treba prilagoditi, lahko sistem samostojno izboljšuje poizvedbe z uporabo Azure SQL ali Microsoft Fabric OneLake ter tako zagotovi, da končno pridobljeni podatki ustrezajo namenu uporabnika.
3. **Razširjeni poteki dela:** Daljše seje se lahko razvijajo, ko se pojavijo nove informacije. Agentni RAG lahko nenehno vključuje nove podatke in spreminja strategije, ko izve več o obravnavanem področju.

## Upravljanje, preglednost in zaupanje

Ko postajajo ti sistemi pri sklepanju vse bolj avtonomni, sta upravljanje in preglednost ključnega pomena:

- **Razložljivo sklepanje:** Model lahko zagotovi revizijsko sled poizvedb, ki jih je izvedel, virov, ki jih je pregledal, in korakov sklepanja, s katerimi je prišel do zaključka. Orodja, kot sta Azure AI Content Safety in Azure AI Tracing / GenAIOps, lahko pomagajo ohranjati preglednost in zmanjševati tveganja.
- **Nadzor pristranskosti in uravnoteženo pridobivanje:** Razvijalci lahko prilagodijo strategije pridobivanja tako, da se upoštevajo uravnoteženi in reprezentativni podatkovni viri, ter redno pregledujejo rezultate in s pomočjo modelov po meri zaznavajo pristranskost ali izkrivljene vzorce v organizacijah, ki napredno uporabljajo podatkovno znanost z Azure Machine Learning.
- **Človeški nadzor in skladnost:** Pri občutljivih nalogah je človeški pregled še vedno bistven. Agentni RAG pri odločitvah z velikimi posledicami ne nadomešča človeške presoje, temveč jo dopolnjuje s ponujanjem temeljiteje preverjenih možnosti.

Bistveno je imeti orodja, ki zagotavljajo jasen zapis dejanj. Brez njih je odpravljanje napak v večstopenjskem procesu lahko zelo težavno. Oglejte si naslednji primer zagona agenta, ki ga je pripravilo podjetje Literal AI (podjetje za Chainlit):

![Primer zagona agenta](../../../translated_images/sl/AgentRunExample.471a94bc40cbdc0c.webp)

## Sklep

Agentni RAG predstavlja naravni razvoj v načinu, kako sistemi umetne inteligence obravnavajo zapletene naloge, ki zahtevajo veliko podatkov. Z uporabo vzorca interakcije v zanki, samostojno izbiro orodij in izboljševanjem poizvedb do doseganja visokokakovostnega rezultata sistem preseže statično sledenje pozivom ter postane prilagodljivejši odločevalec, ki se zaveda konteksta. Čeprav ga še vedno omejujejo infrastruktura in etične smernice, ki jih določijo ljudje, te agentne zmožnosti omogočajo bogatejše, bolj dinamične in navsezadnje uporabnejše interakcije z umetno inteligenco tako za podjetja kot za končne uporabnike.

### Imate še kakšno vprašanje o agentnem RAG?

Pridružite se [strežniku Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), spoznajte druge udeležence, udeležite se uradnih ur in dobite odgovore na vprašanja o agentih umetne inteligence.

## Dodatni viri

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementacija ustvarjanja z razširjanjem informacij (RAG) s storitvijo Azure OpenAI Service: Naučite se uporabljati lastne podatke s storitvijo Azure OpenAI Service. Ta modul Microsoft Learn ponuja izčrpen vodnik za implementacijo RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vrednotenje in opazljivost v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Kaj je agentni RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentni RAG: Celovit vodnik po pridobivanju z razširjanjem informacij na podlagi agentov – Novice iz sveta generativnega RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentski RAG: izboljšajte svoj RAG s preoblikovanjem poizvedb in samopoizvedovanjem! Odprtokuharska knjiga umetne inteligence Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodajanje agentskih plasti v RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Prihodnost asistentov za znanje: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kako zgraditi agentske sisteme RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Uporaba storitve Microsoft Foundry Agent Service za razširitev obsega vaših agentov UI</a>

### Akademski članki

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iterativno izboljševanje s samopovratnimi informacijami</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: jezikovni agenti z verbalnim učenjem s spodbujevanjem</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: veliki jezikovni modeli se lahko samopopravljajo s kritičnim vrednotenjem ob interakciji z orodji</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentsko generiranje, obogateno z iskanjem: pregled agentskega RAG</a>

## Preizkus tega agenta (izbirno)

Ko se naučite uvajati agente v [lekciji 16](../16-deploying-scalable-agents/README.md), lahko hitro preizkusite `TravelRAGAgent` iz te lekcije — tako da preverite, ali njegovi odgovori ostajajo utemeljeni v bazi znanja — z [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Navodila za zagon najdete v [`tests/README.md`](../tests/README.md).

## Prejšnja lekcija

[Oblikovalski vzorec za uporabo orodij](../04-tool-use/README.md)

## Naslednja lekcija

[Gradnja zaupanja vrednih agentov UI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->