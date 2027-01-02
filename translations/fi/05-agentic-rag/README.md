[![Agentic RAG](../../../translated_images/fi/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Agentic RAG

Tällä oppitunnilla esitellään kattavasti Agentic Retrieval-Augmented Generation (Agentic RAG), kehittyvä tekoälyn paradigma, jossa suuret kielimallit (LLM:t) suunnittelevat itsenäisesti seuraavat vaiheensa ja hakevat samalla tietoa ulkoisista lähteistä. Toisin kuin staattisissa haku-ja-luku-malleissa, Agentic RAG sisältää iteratiivisia kutsuja kielimallille, joiden välissä tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Järjestelmä arvioi tuloksia, tarkentaa kyselyjä, kutsuu tarvittaessa lisätyökaluja ja jatkaa tätä sykliä, kunnes se saavuttaa tyydyttävän ratkaisun.

## Johdanto

Tee [Python-muistikirjan](./code_samples/05-python-agent-framework.ipynb)osalta [Foundry-muistikirjan määritys](../00-course-setup/README.md#verify-your-setup). Sen tietämyskanta on muistissa: Azure AI Search -palvelua, indeksiä tai avainta ei tarvita.

Tällä oppitunnilla käsitellään seuraavia aiheita

- **Agentic RAG:n ymmärtäminen:**  Tutustu tekoälyn kehittyvään paradigmaan, jossa suuret kielimallit (LLM:t) suunnittelevat itsenäisesti seuraavat vaiheensa ja hakevat samalla tietoa ulkoisista tietolähteistä.
- **Iteratiivisen tekijä-tarkistaja-mallin ymmärtäminen:** Ymmärrä iteratiivisten kielimallikutsujen muodostama silmukka, jossa vuorottelevat työkalu- tai funktiokutsut ja jäsennellyt tulokset. Sen tarkoituksena on parantaa oikeellisuutta ja käsitellä virheellisesti muodostettuja kyselyjä.
- **Käytännön sovelluksiin tutustuminen:** Tunnista tilanteet, joissa Agentic RAG on erityisen hyödyllinen, kuten oikeellisuutta ensisijaisesti edellyttävät ympäristöt, monimutkaiset tietokantatoiminnot ja pitkät työnkulut.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat/ymmärtää seuraavat asiat:

- **Agentic RAG:n ymmärtäminen:** Tutustu tekoälyn kehittyvään paradigmaan, jossa suuret kielimallit (LLM:t) suunnittelevat itsenäisesti seuraavat vaiheensa ja hakevat samalla tietoa ulkoisista tietolähteistä.
- **Iteratiivinen tekijä-tarkistaja-malli:** Ymmärrä iteratiivisten kielimallikutsujen muodostama silmukka, jossa vuorottelevat työkalu- tai funktiokutsut ja jäsennellyt tulokset. Sen tarkoituksena on parantaa oikeellisuutta ja käsitellä virheellisesti muodostettuja kyselyjä.
- **Päättelyprosessin hallinta:** Ymmärrä, miten järjestelmä hallitsee omaa päättelyprosessiaan ja päättää, miten ongelmia lähestytään ilman ennalta määritettyjä toimintapolkuja.
- **Työnkulku:** Ymmärrä, miten agenttipohjainen malli päättää itsenäisesti hakea markkinatrendiraportteja, tunnistaa kilpailijatietoja, yhdistää sisäisiä myyntilukuja, koota havainnot yhteen ja arvioida strategiaa.
- **Iteratiiviset silmukat, työkalujen integrointi ja muisti:** Tutustu järjestelmän toistuvaan vuorovaikutusmalliin, jossa tila ja muisti säilyvät vaiheiden välillä toistuvien silmukoiden välttämiseksi ja tietoon perustuvien päätösten tekemiseksi.
- **Virhetilanteiden käsittely ja itsekorjaus:** Tutustu järjestelmän tehokkaisiin itsekorjausmekanismeihin, kuten iterointiin ja uusiin kyselyihin, diagnostiikkatyökalujen käyttöön sekä ihmisen valvontaan turvautumiseen.
- **Toimijuuden rajat:** Ymmärrä Agentic RAG:n rajoitukset ja keskity toimialakohtaiseen autonomiaan, infrastruktuuririippuvuuteen ja suojakaiteiden noudattamiseen.
- **Käytännön käyttötapaukset ja hyödyt:** Tunnista tilanteet, joissa Agentic RAG on erityisen hyödyllinen, kuten oikeellisuutta ensisijaisesti edellyttävät ympäristöt, monimutkaiset tietokantatoiminnot ja pitkät työnkulut.
- **Hallinto, läpinäkyvyys ja luottamus:** Tutustu hallinnon ja läpinäkyvyyden merkitykseen, mukaan lukien selitettävä päättely, vinoumien hallinta ja ihmisen valvonta.

## Mitä Agentic RAG on?

Agentic Retrieval-Augmented Generation (Agentic RAG) on kehittyvä tekoälyn paradigma, jossa suuret kielimallit (LLM:t) suunnittelevat itsenäisesti seuraavat vaiheensa ja hakevat samalla tietoa ulkoisista lähteistä. Toisin kuin staattisissa haku-ja-luku-malleissa, Agentic RAG sisältää iteratiivisia kutsuja kielimallille, joiden välissä tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Järjestelmä arvioi tuloksia, tarkentaa kyselyjä, kutsuu tarvittaessa lisätyökaluja ja jatkaa tätä sykliä, kunnes se saavuttaa tyydyttävän ratkaisun. Tämä iteratiivinen ”tekijä-tarkistaja”-malli parantaa oikeellisuutta, käsittelee virheellisesti muodostettuja kyselyjä ja varmistaa laadukkaat tulokset.

Järjestelmä hallitsee aktiivisesti omaa päättelyprosessiaan: se muotoilee epäonnistuneet kyselyt uudelleen, valitsee erilaisia hakumenetelmiä ja yhdistää useita työkaluja, kuten vektorihakua Azure AI Searchissa, SQL-tietokantoja tai mukautettuja sovellusliittymiä, ennen vastauksen viimeistelyä. Agenttipohjaisen järjestelmän keskeinen ominaisuus on sen kyky hallita omaa päättelyprosessiaan. Perinteiset RAG-toteutukset perustuvat ennalta määritettyihin toimintapolkuihin, mutta agenttipohjainen järjestelmä määrittää vaiheiden järjestyksen itsenäisesti löytämänsä tiedon laadun perusteella.

## Agentic Retrieval-Augmented Generationin määrittely (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) on tekoälyn kehityksen kehittyvä paradigma, jossa LLM:t eivät ainoastaan hae tietoa ulkoisista tietolähteistä vaan myös suunnittelevat itsenäisesti seuraavat vaiheensa. Toisin kuin staattisissa haku-ja-luku-malleissa tai huolellisesti käsikirjoitetuissa kehotesarjoissa, Agentic RAG sisältää iteratiivisten kielimallikutsujen silmukan, jossa vuorottelevat työkalu- tai funktiokutsut ja jäsennellyt tulokset. Järjestelmä arvioi joka vaiheessa saamiaan tuloksia, päättää, pitäisikö kyselyjä tarkentaa, kutsuu tarvittaessa lisätyökaluja ja jatkaa tätä sykliä, kunnes se saavuttaa tyydyttävän ratkaisun.

Tämän iteratiivisen ”tekijä-tarkistaja”-toimintamallin tarkoituksena on parantaa oikeellisuutta, käsitellä virheellisesti muodostettuja kyselyjä jäsenneltyihin tietokantoihin (esim. NL2SQL), ja varmistaa tasapainoiset, laadukkaat tulokset. Sen sijaan, että järjestelmä luottaisi ainoastaan huolellisesti suunniteltuihin kehoteputkiin, se hallitsee aktiivisesti omaa päättelyprosessiaan. Se voi muotoilla epäonnistuneet kyselyt uudelleen, valita erilaisia hakumenetelmiä ja yhdistää useita työkaluja, kuten vektorihakua Azure AI Searchissa, SQL-tietokantoja tai mukautettuja sovellusliittymiä, ennen vastauksen viimeistelyä. Näin vältytään tarpeelta käyttää ylen monimutkaisia orkestrointikehyksiä. Sen sijaan suhteellisen yksinkertaisella silmukalla ”LLM-kutsu → työkalun käyttö → LLM-kutsu → …” voidaan tuottaa kehittyneitä ja hyvin perusteltuja tuloksia.

![Agentic RAG:n ydinsilmukka](../../../translated_images/fi/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Päättelyprosessin hallinta

Järjestelmän agenttimaisuuden määrittävä ominaisuus on sen kyky hallita omaa päättelyprosessiaan. Perinteisissä RAG-toteutuksissa ihmiset määrittävät usein mallille ennalta toimintapolun: ajatusketjun, joka määrittelee, mitä haetaan ja milloin.
Aidosti agenttimainen järjestelmä kuitenkin päättää itse, miten ongelmaa lähestytään. Se ei vain suorita käsikirjoitettua toimintaa, vaan määrittää itsenäisesti vaiheiden järjestyksen löytämänsä tiedon laadun perusteella.
Jos sitä esimerkiksi pyydetään laatimaan tuotelanseerausstrategia, se ei luota pelkästään kehotteeseen, jossa koko tutkimus- ja päätöksentekotyönkulku on määritelty. Sen sijaan agenttipohjainen malli päättää itsenäisesti seuraavaa:

1. Hakee ajankohtaisia markkinatrendiraportteja Bing Web Groundingin avulla
2. Tunnistaa olennaiset kilpailijatiedot Azure AI Searchin avulla.
3.	Yhdistää historialliset sisäiset myyntiluvut Azure SQL Databasen avulla.
4. Kokoaa havainnot yhtenäiseksi strategiaksi Azure OpenAI Servicen orkestroimana.
5.	Arvioi strategian puutteiden tai epäjohdonmukaisuuksien varalta ja käynnistää tarvittaessa uuden hakukierroksen.
Kaikista näistä vaiheista – kyselyjen tarkentamisesta, lähteiden valitsemisesta ja iteroinnista, kunnes vastaus on ”hyvä” – päättää malli, ei ihminen ennalta kirjoitetun käsikirjoituksen pohjalta.

## Iteratiiviset silmukat, työkalujen integrointi ja muisti

![Työkalujen integrointiarkkitehtuuri](../../../translated_images/fi/tool-integration.0f569710b5c17c10.webp)

Agenttipohjainen järjestelmä perustuu toistuvaan vuorovaikutusmalliin:

- **Alkukutsu:** Käyttäjän tavoite (eli käyttäjän kehote) annetaan kielimallille.
- **Työkalun kutsuminen:** Jos malli havaitsee puuttuvia tietoja tai monitulkintaisia ohjeita, se valitsee työkalun tai hakumenetelmän – esimerkiksi vektoritietokantakyselyn (esim. Azure AI Searchin hybridihaku yksityisistä tiedoista) tai jäsennellyn SQL-kutsun – lisäkontekstin hankkimiseksi.
- **Arviointi ja tarkentaminen:** Palautetut tiedot tarkasteltuaan malli päättää, ovatko ne riittäviä. Jos eivät, se tarkentaa kyselyä, kokeilee toista työkalua tai muuttaa lähestymistapaansa.
- **Toista, kunnes tulos on tyydyttävä:** Sykli jatkuu, kunnes malli päättelee, että sillä on tarpeeksi selkeää tietoa ja näyttöä lopullisen, hyvin perustellun vastauksen antamiseksi.
- **Muisti ja tila:** Koska järjestelmä säilyttää tilan ja muistin vaiheiden välillä, se voi palauttaa mieleensä aiemmat yritykset ja niiden tulokset, välttää toistuvia silmukoita ja tehdä edetessään paremmin perusteltuja päätöksiä.

Ajan myötä tämä luo vaikutelman ymmärryksen kehittymisestä ja mahdollistaa monimutkaisten, monivaiheisten tehtävien käsittelyn ilman, että ihmisen tarvitsee jatkuvasti puuttua toimintaan tai muokata kehotetta.

## Virhetilanteiden käsittely ja itsekorjaus

Agentic RAG:n autonomiaan kuuluvat myös tehokkaat itsekorjausmekanismit. Kun järjestelmä ajautuu umpikujaan – esimerkiksi hakee epäolennaisia asiakirjoja tai kohtaa virheellisesti muodostettuja kyselyjä – se voi:

- **Iteroida ja tehdä uuden kyselyn:** Sen sijaan, että malli palauttaisi vähäarvoisia vastauksia, se kokeilee uusia hakustrategioita, muotoilee tietokantakyselyjä uudelleen tai tarkastelee vaihtoehtoisia tietojoukkoja.
- **Käyttää diagnostiikkatyökaluja:** Järjestelmä voi kutsua lisäfunktioita, joiden avulla se voi selvittää päättelyvaiheissaan olevia ongelmia tai varmistaa haettujen tietojen oikeellisuuden. Azure AI Tracingin kaltaiset työkalut ovat tärkeitä tehokkaan havainnoitavuuden ja valvonnan mahdollistamiseksi.
- **Turvautua ihmisen valvontaan:** Suuririskisissä tai toistuvasti epäonnistuvissa tilanteissa malli voi ilmaista epävarmuutensa ja pyytää ihmiseltä ohjeita. Kun ihminen antaa korjaavaa palautetta, malli voi hyödyntää opittua jatkossa.

Tämä iteratiivinen ja dynaaminen lähestymistapa auttaa mallia kehittymään jatkuvasti, joten kyseessä ei ole vain kertaluonteinen järjestelmä: se oppii omista virheistään istunnon aikana.

![Itsekorjausmekanismi](../../../translated_images/fi/self-correction.da87f3783b7f174b.webp)

## Toimijuuden rajat

Tehtävän sisällä tapahtuvasta autonomiastaan huolimatta Agentic RAG ei vastaa yleistä tekoälyä. Sen ”agenttimaiset” kyvyt rajoittuvat ihmisten kehittäjien tarjoamiin työkaluihin, tietolähteisiin ja käytäntöihin. Se ei voi keksiä omia työkalujaan tai ylittää sille asetettuja toimialarajoja. Sen sijaan se osaa orkestroida käytettävissä olevia resursseja dynaamisesti.
Keskeisiä eroja kehittyneempiin tekoälymuotoihin ovat seuraavat:

1. **Toimialakohtainen autonomia:** Agentic RAG -järjestelmät keskittyvät saavuttamaan käyttäjän määrittämiä tavoitteita tunnetulla toimialalla. Tulosten parantamiseksi ne voivat käyttää esimerkiksi kyselyjen uudelleenmuotoilua tai työkalujen valintaa.
2. **Infrastruktuuririippuvuus:** Järjestelmän kyvyt riippuvat kehittäjien integroimista työkaluista ja tiedoista. Se ei voi ylittää näitä rajoja ilman ihmisen puuttumista toimintaan.
3. **Suojakaiteiden noudattaminen:** Eettiset ohjeet, vaatimustenmukaisuussäännöt ja liiketoiminnan käytännöt ovat edelleen erittäin tärkeitä. Agentin vapautta rajoittavat aina turvatoimet ja valvontamekanismit (toivottavasti?)

## Käytännön käyttötapaukset ja hyödyt

Agentic RAG on erityisen hyödyllinen tilanteissa, joissa tarvitaan iteratiivista tarkentamista ja täsmällisyyttä:

1. **Oikeellisuus etusijalla -ympäristöt:** Vaatimustenmukaisuuden tarkistuksissa, sääntelyanalyysissä tai oikeudellisessa tutkimuksessa agenttipohjainen malli voi tarkistaa tosiasiat toistuvasti, hyödyntää useita lähteitä ja muotoilla kyselyt uudelleen, kunnes se tuottaa perusteellisesti tarkistetun vastauksen.
2. **Monimutkaiset tietokantatoiminnot:** Kun käsitellään jäsenneltyä dataa, jonka kyselyt usein epäonnistuvat tai vaativat muokkaamista, järjestelmä voi tarkentaa kyselyjään itsenäisesti Azure SQLin tai Microsoft Fabric OneLaken avulla ja varmistaa, että lopullinen haku vastaa käyttäjän tarkoitusta.
3. **Pitkät työnkulut:** Pitkät istunnot voivat kehittyä uuden tiedon tullessa esiin. Agentic RAG voi jatkuvasti ottaa uutta tietoa huomioon ja muuttaa strategiaansa, kun se oppii lisää ongelma-alueesta.

## Hallinto, läpinäkyvyys ja luottamus

Kun näistä järjestelmistä tulee päättelyssään autonomisempia, hallinto ja läpinäkyvyys ovat ratkaisevan tärkeitä:

- **Selitettävä päättely:** Malli voi tarjota tarkastusketjun tekemistään kyselyistä, käyttämistään lähteistä ja johtopäätökseen johtaneista päättelyvaiheista. Työkalut, kuten Azure AI Content Safety ja Azure AI Tracing, / GenAIOps voi auttaa ylläpitämään läpinäkyvyyttä ja vähentämään riskejä.
- **Vinoumien hallinta ja tasapainoinen haku:** Kehittäjät voivat säätää hakustrategioita varmistaakseen, että huomioon otetaan tasapainoiset ja edustavat tietolähteet. Lisäksi he voivat tarkastaa tuloksia säännöllisesti vinoumien tai vääristyneiden mallien havaitsemiseksi. Edistyneitä data-analytiikkatyökaluja käyttävät organisaatiot voivat hyödyntää mukautettuja malleja ja Azure Machine Learningia.
- **Ihmisen valvonta ja vaatimustenmukaisuus:** Arkaluonteisissa tehtävissä ihmisen tekemä tarkistus on edelleen välttämätön. Agentic RAG ei korvaa ihmisen harkintaa suuririskisissä päätöksissä, vaan täydentää sitä tarjoamalla perusteellisemmin tarkistettuja vaihtoehtoja.

On tärkeää, että käytössä on työkaluja, jotka tallentavat toiminnot selkeästi. Ilman niitä monivaiheisen prosessin virheiden selvittäminen voi olla erittäin vaikeaa. Katso seuraava esimerkki Literal AI:lta, (Chainlitin taustalla olevalta yritykseltä,) agentin suorituksesta:

![AgentinSuoritusesimerkki](../../../translated_images/fi/AgentRunExample.471a94bc40cbdc0c.webp)

## Yhteenveto

Agentic RAG edustaa luonnollista kehitystä siinä, miten tekoälyjärjestelmät käsittelevät monimutkaisia, paljon tietoa vaativia tehtäviä. Ottamalla käyttöön toistuvan vuorovaikutusmallin, valitsemalla työkaluja itsenäisesti ja tarkentamalla kyselyjä laadukkaan tuloksen saavuttamiseen asti järjestelmä siirtyy staattisten kehotteiden noudattamisesta mukautuvammaksi ja kontekstitietoisemmaksi päätöksentekijäksi. Vaikka sen toimintaa rajoittavat edelleen ihmisten määrittämät infrastruktuurit ja eettiset ohjeet, nämä agenttimaiset kyvyt mahdollistavat monipuolisemman, dynaamisemman ja lopulta hyödyllisemmän tekoälyn käytön yrityksille ja loppukäyttäjille.

### Onko sinulla lisää kysymyksiä Agentic RAG:sta?

Liity [Microsoft Foundry Discord -palvelimeen](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Toteuta Retrieval Augmented Generation (RAG) Azure OpenAI Servicen avulla: opi käyttämään omia tietojasi Azure OpenAI Servicen kanssa. Tämä Microsoft Learn -moduuli tarjoaa kattavan oppaan RAG:n toteuttamiseen</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Arviointi ja havainnoitavuus Microsoft Foundryssa</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mitä Agentic RAG on | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Täydellinen opas agenttipohjaiseen Retrieval Augmented Generationiin – uutisia RAG:n sukupolvelta</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agenttipohjainen RAG: tehosta RAG-järjestelmääsi kyselyn uudelleenmuotoilulla ja itse kyselyllä! Hugging Facen avoimen lähdekoodin tekoälyn keittokirja</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agenttikerrosten lisääminen RAG-järjestelmään</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Tietoavustajien tulevaisuus: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Näin rakennat agenttipohjaisia RAG-järjestelmiä</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Tekoälyagenttien skaalaaminen Microsoft Foundry Agent Servicen avulla</a>

### Tieteelliset artikkelit

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratiivinen hienosäätö itsepalautteen avulla</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: kieliagentit verbaalisella vahvistusoppimisella</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: suuret kielimallit voivat korjata itseään työkalujen avulla tapahtuvan arvioinnin perusteella</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agenttipohjainen tiedonhakuun perustuva generointi: katsaus agenttipohjaiseen RAG-järjestelmään</a>

## Agentin savutestaus (Valinnainen)

Kun olet oppinut ottamaan agentteja käyttöön oppitunnilla [Oppitunti 16](../16-deploying-scalable-agents/README.md), voit testata tämän oppitunnin `TravelRAGAgent` — tarkistamalla, että sen vastaukset pysyvät tietopohjan mukaisina — komennolla [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Katso [`tests/README.md`](../tests/README.md) ohjeet sen suorittamiseen.

## Edellinen oppitunti

[Työkalujen käytön suunnittelumalli](../04-tool-use/README.md)

## Seuraava oppitunti

[Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->