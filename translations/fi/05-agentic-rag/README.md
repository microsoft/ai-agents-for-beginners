[![Agentic RAG](../../../translated_images/fi/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Näet tämän oppitunnin videon napsauttamalla yllä olevaa kuvaa)_

# Agentic RAG

Tämä oppitunti tarjoaa kattavan yleiskatsauksen Agentic Retrieval-Augmented Generation -menetelmään (Agentic RAG), kehittyvään tekoälyn paradigmaan, jossa suuret kielimallit (LLM) suunnittelevat itsenäisesti seuraavat vaiheensa hakiessaan tietoa ulkoisista lähteistä. Toisin kuin staattisissa haku-ja-lue-malleissa, Agentic RAG sisältää toistuvia kutsuja LLM:lle, joiden lomassa tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Järjestelmä arvioi tuloksia, tarkentaa kyselyitä, ottaa tarvittaessa käyttöön lisätyökaluja ja jatkaa tätä sykliä, kunnes saavutetaan tyydyttävä ratkaisu.

## Johdanto

Tee [Python-muistikirjaa](./code_samples/05-python-agent-framework.ipynb) varten [Foundry-muistikirjan määritys](../00-course-setup/README.md#verify-your-setup). Sen tietämyskanta on muistissa: Azure AI Search -palvelua, indeksiä tai avainta ei tarvita.

Tässä oppitunnissa käsitellään seuraavia aiheita:

- **Agentic RAG -menetelmän ymmärtäminen:** Tutustu tekoälyn kehittyvään paradigmaan, jossa suuret kielimallit (LLM) suunnittelevat itsenäisesti seuraavat vaiheensa hakiessaan tietoa ulkoisista tietolähteistä.
- **Toistuvan tekijä-tarkistaja-työskentelytavan ymmärtäminen:** Perehdy LLM:lle tehtävien toistuvien kutsujen muodostamaan silmukkaan, jonka lomassa tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Sen tarkoituksena on parantaa oikeellisuutta ja käsitellä virheellisiä kyselyitä.
- **Käytännön sovellusten tutkiminen:** Tunnista tilanteet, joissa Agentic RAG pääsee oikeuksiinsa, kuten oikeellisuutta ensisijaisesti vaativat ympäristöt, monimutkaiset tietokantatoiminnot ja pitkät työnkulut.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat tai ymmärrät seuraavaa:

- **Agentic RAG -menetelmän ymmärtäminen:** Tutustu tekoälyn kehittyvään paradigmaan, jossa suuret kielimallit (LLM) suunnittelevat itsenäisesti seuraavat vaiheensa hakiessaan tietoa ulkoisista tietolähteistä.
- **Toistuva tekijä-tarkistaja-työskentelytapa:** Ymmärrä LLM:lle tehtävien toistuvien kutsujen muodostama silmukka, jonka lomassa tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Sen tarkoituksena on parantaa oikeellisuutta ja käsitellä virheellisiä kyselyitä.
- **Päättelyprosessin hallinta:** Ymmärrä järjestelmän kyky hallita omaa päättelyprosessiaan ja tehdä päätöksiä ongelmien ratkaisemisesta turvautumatta ennalta määritettyihin polkuihin.
- **Työnkulku:** Ymmärrä, miten agenttimainen malli päättää itsenäisesti hakea markkinatrendiraportteja, tunnistaa kilpailijoita koskevia tietoja, yhdistää sisäisiä myyntimittareita, koostaa havainnot ja arvioi strategian.
- **Iteratiiviset silmukat, työkalujen integrointi ja muisti:** Tutustu siihen, miten järjestelmä hyödyntää silmukassa tapahtuvaa vuorovaikutusta ja säilyttää tilan ja muistin vaiheiden välillä välttääkseen toistuvat silmukat ja tehdäkseen tietoon perustuvia päätöksiä.
- **Virhetilanteiden käsittely ja itsekorjaus:** Tutki järjestelmän tehokkaita itsekorjausmekanismeja, kuten iterointia ja uudelleenhakua, diagnostiikkatyökalujen käyttöä ja turvautumista ihmisen valvontaan.
- **Toimijuuden rajat:** Ymmärrä Agentic RAG:n rajoitukset keskittyen toimialakohtaiseen autonomiaan, infrastruktuuririippuvuuteen ja suojakaiteiden noudattamiseen.
- **Käytännön käyttötapaukset ja arvo:** Tunnista tilanteet, joissa Agentic RAG pääsee oikeuksiinsa, kuten oikeellisuutta ensisijaisesti vaativat ympäristöt, monimutkaiset tietokantatoiminnot ja pitkät työnkulut.
- **Hallinto, läpinäkyvyys ja luottamus:** Tutustu hallinnon ja läpinäkyvyyden merkitykseen, mukaan lukien selitettävä päättely, vinoumien hallinta ja ihmisen valvonta.

## Mikä on Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) on kehittyvä tekoälyn paradigma, jossa suuret kielimallit (LLM) suunnittelevat itsenäisesti seuraavat vaiheensa hakiessaan tietoa ulkoisista lähteistä. Toisin kuin staattisissa haku-ja-lue-malleissa, Agentic RAG sisältää toistuvia kutsuja LLM:lle, joiden lomassa tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Järjestelmä arvioi tuloksia, tarkentaa kyselyitä, ottaa tarvittaessa käyttöön lisätyökaluja ja jatkaa tätä sykliä, kunnes saavutetaan tyydyttävä ratkaisu. Tämä iteratiivinen ”tekijä-tarkistaja”-työskentelytapa parantaa oikeellisuutta, käsittelee virheellisiä kyselyitä ja varmistaa laadukkaat tulokset.

Järjestelmä hallitsee aktiivisesti omaa päättelyprosessiaan, kirjoittaa epäonnistuneet kyselyt uudelleen, valitsee eri hakumenetelmiä ja yhdistää useita työkaluja — kuten vektorihakua Azure AI Searchissa, SQL-tietokantoja tai mukautettuja rajapintoja — ennen vastauksen viimeistelyä. Agenttimaisen järjestelmän tunnusomainen ominaisuus on sen kyky hallita omaa päättelyprosessiaan. Perinteiset RAG-toteutukset perustuvat ennalta määritettyihin polkuihin, mutta agenttimainen järjestelmä määrittää vaiheiden järjestyksen itsenäisesti löytämänsä tiedon laadun perusteella.

## Agentic Retrieval-Augmented Generation -menetelmän (Agentic RAG) määrittely

Agentic Retrieval-Augmented Generation (Agentic RAG) on tekoälyn kehittämisen kehittyvä paradigma, jossa LLM:t eivät ainoastaan hae tietoa ulkoisista tietolähteistä vaan myös suunnittelevat itsenäisesti seuraavat vaiheensa. Toisin kuin staattisissa haku-ja-lue-malleissa tai huolellisesti käsikirjoitetuissa kehoterakenteissa, Agentic RAG sisältää toistuvien LLM-kutsujen silmukan, jonka lomassa tehdään työkalu- tai funktiokutsuja ja tuotetaan jäsenneltyjä tuloksia. Jokaisessa vaiheessa järjestelmä arvioi saamiaan tuloksia, päättää, pitäisikö kyselyitä tarkentaa, ottaa tarvittaessa käyttöön lisätyökaluja ja jatkaa tätä sykliä, kunnes se saavuttaa tyydyttävän ratkaisun.

Tämän iteratiivisen ”tekijä-tarkistaja”-toimintatavan tarkoituksena on parantaa oikeellisuutta, käsitellä jäsenneltyihin tietokantoihin kohdistuvia virheellisiä kyselyitä (esim. NL2SQL) ja varmistaa tasapainoiset, laadukkaat tulokset. Sen sijaan, että järjestelmä turvautuisi pelkästään huolellisesti suunniteltuihin kehotejärjestelmiin, se hallitsee aktiivisesti omaa päättelyprosessiaan. Se voi kirjoittaa epäonnistuneet kyselyt uudelleen, valita eri hakumenetelmiä ja yhdistää useita työkaluja — kuten vektorihakua Azure AI Searchissa, SQL-tietokantoja tai mukautettuja rajapintoja — ennen vastauksen viimeistelyä. Näin ei tarvita tarpeettoman monimutkaisia orkestrointikehyksiä. Sen sijaan suhteellisen yksinkertainen silmukka ”LLM-kutsu → työkalun käyttö → LLM-kutsu → …” voi tuottaa hienostuneita ja hyvin perusteltuja tuloksia.

![Agentic RAG:n perussilmukka](../../../translated_images/fi/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Päättelyprosessin hallinta

Järjestelmän agenttimaiseksi tekevä tunnusomainen ominaisuus on sen kyky hallita omaa päättelyprosessiaan. Perinteiset RAG-toteutukset riippuvat usein siitä, että ihmiset määrittävät mallille ennakkoon toimintapolun: ajatusketjun, joka määrittää, mitä haetaan ja milloin.
Mutta kun järjestelmä on aidosti agenttimainen, se päättää sisäisesti, miten ongelmaa lähestytään. Se ei vain suorita käsikirjoitusta, vaan määrittää itsenäisesti vaiheiden järjestyksen löytämänsä tiedon laadun perusteella.
Jos sitä esimerkiksi pyydetään luomaan tuotelanseerausstrategia, se ei turvaudu pelkästään kehotteeseen, jossa määritellään koko tutkimus- ja päätöksentekotyönkulku. Sen sijaan agenttimainen malli päättää itsenäisesti:

1. Hakemaan ajankohtaisia markkinatrendiraportteja Bing Web Groundingin avulla
2. Tunnistamaan olennaiset kilpailijatiedot Azure AI Searchin avulla.
3.	Yhdistämään aiempia sisäisiä myyntimittareita Azure SQL Database -palvelun avulla.
4. Koostamaan havainnot yhtenäiseksi strategiaksi Azure OpenAI Servicen avulla.
5.	Arvioimaan strategian puutteiden tai ristiriitaisuuksien varalta ja käynnistämään tarvittaessa uuden hakukierroksen.
Kaikki nämä vaiheet — kyselyiden tarkentaminen, lähteiden valinta ja iterointi, kunnes malli on ”tyytyväinen” vastaukseen — ovat mallin itsensä päättämiä, eivät ihmisen ennalta käsikirjoittamia.

## Iteratiiviset silmukat, työkalujen integrointi ja muisti

![Työkalujen integroinnin arkkitehtuuri](../../../translated_images/fi/tool-integration.0f569710b5c17c10.webp)

Agenttimainen järjestelmä perustuu vuorovaikutuksen silmukkaan:

- **Alkukutsu:** Käyttäjän tavoite (eli käyttäjän kehote) annetaan LLM:lle.
- **Työkalun kutsuminen:** Jos malli tunnistaa puuttuvia tietoja tai monitulkintaisia ohjeita, se valitsee työkalun tai hakumenetelmän — esimerkiksi vektoritietokantakyselyn (kuten Azure AI Searchin Hybrid-haun yksityisistä tiedoista) tai jäsennellyn SQL-kutsun — kerätäkseen lisää kontekstia.
- **Arviointi ja tarkentaminen:** Tarkasteltuaan palautettuja tietoja malli päättää, riittävätkö ne. Jos eivät, se tarkentaa kyselyä, kokeilee toista työkalua tai muuttaa toimintatapaansa.
- **Toistetaan, kunnes tulos on tyydyttävä:** Sykli jatkuu, kunnes malli katsoo, että sillä on riittävästi selkeyttä ja näyttöä hyvin perustellun lopullisen vastauksen antamiseen.
- **Muisti ja tila:** Koska järjestelmä säilyttää tilan ja muistin vaiheiden välillä, se voi palauttaa mieleensä aiemmat yritykset ja niiden tulokset, välttää toistuvia silmukoita ja tehdä edetessään tietoon perustuvampia päätöksiä.

Ajan myötä tämä luo vaikutelman kehittyvästä ymmärryksestä ja mahdollistaa mallille monimutkaisten, monivaiheisten tehtävien suorittamisen ilman, että ihmisen tarvitsee jatkuvasti puuttua toimintaan tai muokata kehotetta.

## Virhetilanteiden käsittely ja itsekorjaus

Agentic RAG:n autonomiaan kuuluu myös tehokkaat itsekorjausmekanismit. Kun järjestelmä joutuu umpikujaan — esimerkiksi hakee epäolennaisia asiakirjoja tai kohtaa virheellisiä kyselyitä — se voi:

- **Iteroida ja tehdä uuden haun:** Sen sijaan, että malli antaisi vähän hyötyä sisältäviä vastauksia, se kokeilee uusia hakustrategioita, kirjoittaa tietokantakyselyt uudelleen tai tarkastelee vaihtoehtoisia tietojoukkoja.
- **Käyttää diagnostiikkatyökaluja:** Järjestelmä voi kutsua lisätoimintoja, joiden tarkoituksena on auttaa sitä selvittämään päättelynsä vaiheita tai vahvistamaan haettujen tietojen oikeellisuus. Azure AI Tracingin kaltaiset työkalut ovat tärkeitä tehokkaan havainnoitavuuden ja valvonnan mahdollistamiseksi.
- **Turvautua ihmisen valvontaan:** Suuririskisissä tai toistuvasti epäonnistuvissa tilanteissa malli voi tuoda esiin epävarmuutensa ja pyytää ihmiseltä ohjeita. Kun ihminen antaa korjaavaa palautetta, malli voi hyödyntää oppimaansa jatkossa.

Tämä iteratiivinen ja dynaaminen lähestymistapa auttaa mallia kehittymään jatkuvasti ja varmistaa, ettei se ole vain kertakäyttöinen järjestelmä vaan oppii myös virheistään istunnon aikana.

![Itsekorjausmekanismi](../../../translated_images/fi/self-correction.da87f3783b7f174b.webp)

## Toimijuuden rajat

Vaikka Agentic RAG on tehtävän sisällä autonominen, se ei ole rinnastettavissa yleiseen tekoälyyn (AGI). Sen ”agenttimaiset” kyvyt rajoittuvat ihmisten kehittäjien tarjoamiin työkaluihin, tietolähteisiin ja käytäntöihin. Se ei voi keksiä omia työkalujaan tai ylittää asetettuja toimialarajoja. Sen sijaan se osaa orkestroida käytettävissä olevia resursseja dynaamisesti.
Keskeisiä eroja kehittyneempiin tekoälymuotoihin ovat:

1. **Toimialakohtainen autonomia:** Agentic RAG -järjestelmät keskittyvät saavuttamaan käyttäjän määrittämiä tavoitteita tunnetulla toimialalla ja käyttävät tulosten parantamiseen esimerkiksi kyselyiden uudelleenkirjoittamista tai työkalujen valintaa.
2. **Riippuvuus infrastruktuurista:** Järjestelmän kyvyt riippuvat kehittäjien integroimista työkaluista ja tiedoista. Se ei voi ylittää näitä rajoja ilman ihmisen puuttumista asiaan.
3. **Suojakaiteiden noudattaminen:** Eettiset ohjeet, vaatimustenmukaisuussäännöt ja liiketoimintakäytännöt ovat edelleen erittäin tärkeitä. Agentin toimintavapautta rajoittavat aina turvatoimet ja valvontamekanismit (toivottavasti).

## Käytännön käyttötapaukset ja arvo

Agentic RAG pääsee oikeuksiinsa tilanteissa, joissa tarvitaan iteratiivista tarkentamista ja täsmällisyyttä:

1. **Oikeellisuutta ensisijaisesti vaativat ympäristöt:** Vaatimustenmukaisuuden tarkastuksissa, sääntelyanalyysissä tai juridisessa tutkimuksessa agenttimainen malli voi tarkistaa tosiasiat toistuvasti, perehtyä useisiin lähteisiin ja kirjoittaa kyselyt uudelleen, kunnes se tuottaa perusteellisesti tarkistetun vastauksen.
2. **Monimutkaiset tietokantatoiminnot:** Kun käsitellään jäsenneltyä tietoa, jonka kyselyt epäonnistuvat usein tai vaativat muokkausta, järjestelmä voi tarkentaa kyselyitään itsenäisesti Azure SQLin tai Microsoft Fabric OneLaken avulla ja varmistaa, että lopullinen haku vastaa käyttäjän tarkoitusta.
3. **Pitkät työnkulut:** Pitkään jatkuvat istunnot voivat kehittyä uuden tiedon tullessa esiin. Agentic RAG voi sisällyttää jatkuvasti uusia tietoja ja muuttaa strategiaansa, kun se oppii lisää ongelmakentästä.

## Hallinto, läpinäkyvyys ja luottamus

Kun näiden järjestelmien päättely muuttuu autonomisemmaksi, hallinto ja läpinäkyvyys ovat ratkaisevan tärkeitä:

- **Selitettävä päättely:** Malli voi tarjota tarkastusketjun tekemistään kyselyistä, käyttämistään lähteistä ja johtopäätökseensä johtaneista päättelyvaiheista. Azure AI Content Safetyn ja Azure AI Tracingin / GenAIOpsin kaltaiset työkalut voivat auttaa säilyttämään läpinäkyvyyden ja vähentämään riskejä.
- **Vinoumien hallinta ja tasapainoinen haku:** Kehittäjät voivat säätää hakustrategioita varmistaakseen, että huomioon otetaan tasapainoisia ja edustavia tietolähteitä, sekä tarkastaa tulosteita säännöllisesti vinoumien tai vääristyneiden mallien havaitsemiseksi. Tähän voidaan käyttää Azure Machine Learningia hyödyntävien edistyneen data-analytiikan organisaatioiden mukautettuja malleja.
- **Ihmisen valvonta ja vaatimustenmukaisuus:** Herkissä tehtävissä ihmisen tekemä tarkistus on edelleen välttämätöntä. Agentic RAG ei korvaa ihmisen harkintakykyä suuririskisissä päätöksissä, vaan täydentää sitä tarjoamalla perusteellisemmin tarkistettuja vaihtoehtoja.

Toimista selkeän tallenteen tarjoavien työkalujen käyttö on välttämätöntä. Ilman niitä monivaiheisen prosessin virheiden selvittäminen voi olla hyvin vaikeaa. Katso seuraava esimerkki Literal AI:lta (Chainlitin taustalla olevalta yritykseltä) agentin suorittamasta ajosta:

![Agentin ajon esimerkki](../../../translated_images/fi/AgentRunExample.471a94bc40cbdc0c.webp)

## Yhteenveto

Agentic RAG on luonteva kehitysaskel siinä, miten tekoälyjärjestelmät käsittelevät monimutkaisia ja dataintensiivisiä tehtäviä. Ottamalla käyttöön silmukassa tapahtuvan vuorovaikutuksen, valitsemalla työkaluja itsenäisesti ja tarkentamalla kyselyitä, kunnes tulos on laadukas, järjestelmä siirtyy staattisten kehotteiden seuraamisesta mukautuvampaan ja kontekstitietoisempaan päätöksentekoon. Vaikka nämä agenttimaiset kyvyt ovat edelleen ihmisten määrittämien infrastruktuurien ja eettisten ohjeiden rajoittamia, ne mahdollistavat monipuolisemmat, dynaamisemmat ja lopulta hyödyllisemmät tekoälyvuorovaikutukset sekä yrityksille että loppukäyttäjille.

### Lisää kysyttävää Agentic RAG:stä?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D), tapaa muita oppijoita, osallistu neuvontatunneille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Toteuta haulla täydennettyä generointia (RAG) Azure OpenAI Servicen avulla: Opi käyttämään omia tietojasi Azure OpenAI Servicen kanssa. Tämä Microsoft Learn -moduuli tarjoaa kattavan oppaan RAG:n toteuttamiseen</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Arviointi ja havainnoitavuus Microsoft Foundryssa</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mikä on Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kattava opas agenttipohjaiseen haulla täydennettyyn generointiin – Uutisia RAG:n sukupolvelta</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agenttinen RAG: tehosta RAG-järjestelmääsi kyselyn uudelleenmuotoilulla ja itse kyselyllä! Hugging Face - avoimen lähdekoodin tekoälykeittokirja</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agenttisten kerrosten lisääminen RAG-järjestelmään</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Tietoavustajien tulevaisuus: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agenttisten RAG-järjestelmien rakentaminen</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Tekoälyagenttien skaalaaminen Microsoft Foundry Agent Servicen avulla</a>

### Tieteelliset artikkelit

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratiivinen jalostaminen itsepalautteen avulla</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: kieliagentit sanallisen vahvistusoppimisen avulla</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: suuret kielimallit voivat korjata itseään työkalujen avulla tapahtuvan kritiikin avulla</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agenttinen haulla täydennetty generointi: katsaus agenttiseen RAG-järjestelmään</a>

## Tämän agentin smoke-testaus (valinnainen)

Kun olet oppinut ottamaan agentteja käyttöön [oppitunnilla 16](../16-deploying-scalable-agents/README.md), voit smoke-testata tämän oppitunnin `TravelRAGAgent`-ominaisuutta — tarkistamalla, että sen vastaukset pysyvät tietopohjan mukaisina — [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json)-työkalulla. Katso [`tests/README.md`](../tests/README.md), niin saat ohjeet sen suorittamiseen.

## Edellinen oppitunti

[Työkalujen käyttö -suunnittelumalli](../04-tool-use/README.md)

## Seuraava oppitunti

[Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->