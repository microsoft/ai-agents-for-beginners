# Muisti tekoälyagenteille 
[![Agentin muisti](../../../translated_images/fi/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Tekoälyagenttien luomisen ainutlaatuisista eduista puhuttaessa esiin nostetaan yleensä kaksi asiaa: kyky kutsua työkaluja tehtävien suorittamiseksi ja kyky kehittyä ajan myötä. Muisti on perusta itseään kehittävien agenttien luomiselle, jotta voimme tarjota käyttäjillemme parempia kokemuksia.

Tässä oppitunnissa tarkastelemme, mitä muisti tarkoittaa tekoälyagenteille, miten sitä voidaan hallita ja miten sitä voidaan hyödyntää sovellustemme eduksi.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

• **Tekoälyagentin muistin ymmärtäminen**: Mitä muisti on ja miksi se on tärkeää agenteille.

• **Muistin toteuttaminen ja tallentaminen**: Käytännön menetelmiä muistitoimintojen lisäämiseen tekoälyagentteihin keskittyen lyhyt- ja pitkäkestoiseen muistiin.

• **Tekoälyagenttien saaminen kehittymään itsenäisesti**: Miten muisti auttaa agentteja oppimaan aiemmista vuorovaikutuksista ja kehittymään ajan myötä.

## Saatavilla olevat toteutukset

Tämä oppitunti sisältää kaksi kattavaa muistikirjaopasta:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Toteuttaa muistin Mem0:n ja Azure AI Searchin avulla Microsoft Agent Frameworkissa

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Toteuttaa rakenteisen muistin Cognee-sovelluksella: rakentaa automaattisesti upotuksiin perustuvan tietämysgraafin, visualisoi graafin ja hakee tietoa älykkäästi

## Oppimistavoitteet

Oppitunnin suoritettuasi osaat:

• **erottaa toisistaan tekoälyagenttien eri muistityypit**, kuten työmuistin, lyhytkestoisen muistin ja pitkäkestoisen muistin sekä erikoistuneet muodot, kuten persoonamuistin ja episodisen muistin.

• **toteuttaa ja hallita tekoälyagenttien lyhyt- ja pitkäkestoista muistia** Microsoft Agent Frameworkin avulla hyödyntäen työkaluja, kuten Mem0, Cognee ja Whiteboard-muisti, sekä integroimalla ne Azure AI Searchiin.

• **ymmärtää itseään kehittävien tekoälyagenttien taustalla olevat periaatteet** ja sen, miten vankat muistinhallintajärjestelmät edistävät jatkuvaa oppimista ja mukautumista.

## Tekoälyagentin muistin ymmärtäminen

Pohjimmiltaan **tekoälyagenttien muistilla tarkoitetaan mekanismeja, joiden avulla ne voivat säilyttää ja palauttaa mieleen tietoja**. Nämä tiedot voivat olla keskustelun yksityiskohtia, käyttäjän mieltymyksiä, aiempia toimia tai jopa opittuja malleja.

Ilman muistia tekoälysovellukset ovat usein tilattomia, eli jokainen vuorovaikutus alkaa alusta. Tämä johtaa toisteiseen ja turhauttavaan käyttökokemukseen, jossa agentti ”unohtaa” aiemman kontekstin tai mieltymykset.

### Miksi muisti on tärkeä?

Agentin älykkyys liittyy vahvasti sen kykyyn palauttaa mieleen aiempia tietoja ja hyödyntää niitä. Muistin ansiosta agentit voivat olla:

• **Pohdiskelevia**: Oppia aiemmista toimista ja niiden tuloksista.

• **Vuorovaikutteisia**: Säilyttää kontekstin jatkuvan keskustelun ajan.

• **Aloitteellisia ja reaktiivisia**: Ennakoida tarpeita tai vastata asianmukaisesti aiempien tietojen perusteella.

• **Itsenäisiä**: Toimia itsenäisemmin hyödyntämällä tallennettua tietoa.

Muistin toteuttamisen tavoitteena on tehdä agenteista entistä **luotettavampia ja kyvykkäämpiä**.

### Muistityypit

#### Työmuisti

Ajattele sitä muistilappuna, jota agentti käyttää yksittäisen käynnissä olevan tehtävän tai ajatusprosessin aikana. Se sisältää välittömät tiedot, joita tarvitaan seuraavan vaiheen laskemiseen.

Tekoälyagenteilla työmuistiin tallentuu usein keskustelun olennaisin sisältö, vaikka koko keskusteluhistoria olisi pitkä tai sitä olisi lyhennetty. Työmuisti keskittyy poimimaan keskeiset asiat, kuten vaatimukset, ehdotukset, päätökset ja toimet.

**Esimerkki työmuistista**

Matkanvarausagentin työmuistiin voidaan tallentaa käyttäjän nykyinen pyyntö, esimerkiksi ”Haluan varata matkan Pariisiin”. Tämä nimenomainen vaatimus säilytetään agentin välittömässä kontekstissa nykyisen vuorovaikutuksen ohjaamiseksi.

#### Lyhytkestoinen muisti

Tällainen muisti säilyttää tietoja yhden keskustelun tai istunnon ajan. Se muodostaa nykyisen keskustelun kontekstin, jonka avulla agentti voi viitata keskustelun aiempiin vuoroihin.

Esimerkiksi [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) in Python SDK:n esimerkeissä tämä vastaa `AgentSession`, joka luodaan kohteella `agent.create_session()`. Istunto on kehyksen sisäinen lyhytkestoinen muisti: se pitää keskustelun kontekstin saatavilla, kun samaa istuntoa käytetään uudelleen, mutta konteksti ei säily istunnon päättyessä tai sovelluksen käynnistyessä uudelleen. Käytä pitkäkestoista muistia tiedoille ja mieltymyksille, joiden on säilyttävä istuntojen välillä. Se toteutetaan yleensä tietokannan, vektori-indeksin tai muun pysyvän tallennuspaikan avulla.

**Esimerkki lyhytkestoisesta muistista**

Jos käyttäjä kysyy ”Paljonko lento Pariisiin maksaisi?” ja jatkaa sitten kysymällä ”Entä majoitus siellä?”, lyhytkestoinen muisti auttaa agenttia ymmärtämään, että ”siellä” tarkoittaa ”Pariisissa” saman keskustelun aikana.

#### Pitkäkestoinen muisti

Nämä tiedot säilyvät useiden keskustelujen tai istuntojen ajan. Niiden ansiosta agentit voivat muistaa käyttäjän mieltymyksiä, aiempia vuorovaikutuksia tai yleistä tietoa pitkällä aikavälillä. Tämä on tärkeää personoinnin kannalta.

**Esimerkki pitkäkestoisesta muistista**

Pitkäkestoiseen muistiin voidaan tallentaa esimerkiksi, että ”Ben pitää laskettelusta ja ulkoilusta, nauttii kahvista vuoristonäkymän äärellä ja haluaa välttää vaativia laskettelurinteitä aiemman loukkaantumisen vuoksi”. Aiemmista vuorovaikutuksista opitut tiedot vaikuttavat suosituksiin tulevilla matkan suunnittelukerroilla ja tekevät niistä erittäin henkilökohtaisia.

#### Persoonamuisti

Tämä erikoistunut muistityyppi auttaa agenttia kehittämään johdonmukaisen ”persoonallisuuden” tai ”roolin”. Sen avulla agentti voi muistaa itseään tai sille tarkoitettua roolia koskevia yksityiskohtia, mikä tekee vuorovaikutuksesta sujuvampaa ja kohdennetumpaa.

**Esimerkki persoonamuistista**
Jos matka-agentti on suunniteltu ”asiantuntevaksi laskettelumatkojen suunnittelijaksi”, persoonamuisti voi vahvistaa tätä roolia ja ohjata vastauksia asiantuntijan sävyn ja tietämyksen mukaisiksi.

#### Työnkulku/Episodinen muisti

Tämä muisti tallentaa agentin suorittamien vaiheiden järjestyksen monimutkaisen tehtävän aikana, mukaan lukien onnistumiset ja epäonnistumiset. Se on kuin tiettyjen ”episodien” tai aiempien kokemusten muistamista niistä oppimista varten.

**Esimerkki episodisesta muistista**

Jos agentti yritti varata tietyn lennon mutta varaus epäonnistui saatavuuden puuttumisen vuoksi, episodinen muisti voi tallentaa epäonnistumisen. Näin agentti voi yrittää varata vaihtoehtoisen lennon tai kertoa ongelmasta käyttäjälle paremmin perustellusti seuraavalla yrityksellä.

#### Kohdemuisti

Tähän sisältyy tiettyjen kohteiden, (kuten ihmisten, paikkojen tai asioiden,) ja tapahtumien poimiminen ja muistaminen keskusteluista. Sen avulla agentti voi muodostaa jäsennellyn käsityksen keskustelun keskeisistä asioista.

**Esimerkki kohdemuistista**

Aiemmasta matkasta käydystä keskustelusta agentti voi poimia kohteiksi ”Pariisin”, ”Eiffel-tornin” ja ”illallisen Le Chat Noir -ravintolassa”. Tulevassa keskustelussa agentti voi muistaa ”Le Chat Noirin” ja tarjoutua tekemään sinne uuden pöytävarauksen.

#### Rakenteinen RAG (RAG eli hakua hyödyntävä generointi)

Vaikka RAG on laajempi tekniikka, ”rakenteinen RAG” on merkittävä tehokkaana muistiteknologiana. Se poimii tiivistä, rakenteista tietoa erilaisista lähteistä, (kuten keskusteluista, sähköposteista ja kuvista,) ja käyttää sitä parantamaan vastausten tarkkuutta, kattavuutta ja nopeutta. Toisin kuin perinteinen RAG, joka perustuu yksinomaan semanttiseen samankaltaisuuteen, rakenteinen RAG hyödyntää tiedon luontaista rakennetta.

**Esimerkki rakenteisesta RAGista**

Sen sijaan, että rakenteinen RAG vain etsisi vastaavia avainsanoja, se voi jäsentää lennon tiedot, (kuten määränpään, päivämäärän, kellonajan ja lentoyhtiön,) sähköpostista ja tallentaa ne rakenteisessa muodossa. Näin voidaan esittää tarkkoja kysymyksiä, kuten ”Minkä lennon varasin Pariisiin tiistaina?”

## Muistin toteuttaminen ja tallentaminen

Muistin toteuttamiseen tekoälyagenteissa kuuluu järjestelmällinen prosessi **muistin hallitsemiseksi,**, johon sisältyy tietojen luominen, tallentaminen, hakeminen, integrointi, päivittäminen ja jopa ”unohtaminen” (eli poistaminen) Muistista hakeminen on erityisen tärkeää.

### Erikoistuneet muistin työkalut

#### Mem0

Yksi tapa tallentaa ja hallita agentin muistia on käyttää erikoistuneita työkaluja, kuten Mem0:aa. Mem0 toimii pysyvänä muistikerroksena, jonka avulla agentit voivat palauttaa mieleen olennaisia vuorovaikutuksia, tallentaa käyttäjän mieltymyksiä ja tosiasioihin perustuvaa kontekstia sekä oppia ajan mittaan onnistumisista ja epäonnistumisista. Ajatuksena on muuttaa tilattomat agentit tilallisiksi.

Se toimii **kaksivaiheisen muistiputken avulla: poiminta ja päivitys.**. Ensin agentin keskustelusäikeeseen lisätyt viestit lähetetään Mem0-palveluun, joka käyttää suurta kielimallia ((LLM)) keskusteluhistorian tiivistämiseen ja uusien muistojen poimimiseen. Tämän jälkeen LLM-pohjainen päivitysvaihe määrittää, lisätäänkö, muokataanko vai poistetaanko näitä muistoja, ja tallentaa ne hybriditietovarastoon, johon voi sisältyä vektori-, graafi- ja avain-arvotietokantoja. Järjestelmä tukee myös erilaisia muistityyppejä ja voi hyödyntää graafimuistia kohteiden välisten suhteiden hallintaan.

#### Cognee

Toinen tehokas lähestymistapa on käyttää **Cognee-sovellusta,**, tekoälyagenteille tarkoitettua avoimen lähdekoodin semanttista muistia, joka muuntaa rakenteiset ja rakenteettomat tiedot upotuksiin perustuviksi kyseltäviksi tietämysgraafeiksi. Cognee tarjoaa **kahden tallennuspaikan arkkitehtuurin,** jossa yhdistyvät vektorien samankaltaisuushaku ja graafien suhteet. Näin agentit ymmärtävät paitsi sen, mitkä tiedot ovat samankaltaisia, myös sen, miten käsitteet liittyvät toisiinsa.

Sen vahvuuksiin kuuluu **hybridihaut,** joissa yhdistyvät vektorien samankaltaisuus, graafirakenne ja LLM-päättely: raakadatasta poimittujen osien hausta graafit huomioivaan kysymyksiin vastaamiseen. Järjestelmä ylläpitää **elävää muistia,** joka kehittyy ja kasvaa mutta pysyy kyseltävissä yhtenä yhdistettynä graafina ja tukee sekä lyhytkestoista istuntokontekstia että pitkäkestoista pysyvää muistia.

Cognee-muistikirjaopas ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) havainnollistaa tämän yhtenäisen muistikerroksen rakentamista käytännön esimerkein. Niissä käsitellään erilaisten tietolähteiden tuomista järjestelmään, tietämysgraafin visualisointia ja kyselyjen tekemistä eri hakustrategioilla, jotka on räätälöity agenttien tarpeisiin.

### Muistin tallentaminen RAGin avulla

Erikoistuneiden muistityökalujen, kuten Mem0:n, lisäksi voit hyödyntää tehokkaita hakupalveluja, kuten **Azure AI Searchia muistojen tallentamisen ja hakemisen taustajärjestelmänä,**, erityisesti rakenteista RAGia varten.

Näin agentin vastaukset voidaan ankkuroida omiin tietoihisi, mikä varmistaa niiden paremman olennaisuuden ja tarkkuuden. Azure AI Searchia voidaan käyttää käyttäjäkohtaisten matkamuistojen, tuoteluetteloiden tai minkä tahansa muun toimialakohtaisen tiedon tallentamiseen.

Azure AI Search tukee esimerkiksi **rakenteista RAGia,**, joka soveltuu erinomaisesti tiiviin, rakenteisen tiedon poimimiseen ja hakemiseen suurista aineistoista, kuten keskusteluhistorioista, sähköposteista tai jopa kuvista. Tämä tarjoaa perinteiseen tekstin osiin jakamiseen ja upotuksiin perustuvaan lähestymistapaan verrattuna ”yli-inhimillistä tarkkuutta ja kattavuutta”.

## Tekoälyagenttien saaminen kehittymään itsenäisesti

Itseään kehittävien agenttien yleisessä toimintamallissa otetaan käyttöön erillinen **"tietämysagentti."**. Tämä erillinen agentti tarkkailee käyttäjän ja ensisijaisen agentin välistä keskustelua. Sen tehtävänä on:

1. **Tunnistaa arvokasta tietoa**: Määrittää, kannattaako jokin keskustelun osa tallentaa yleiseksi tiedoksi tai käyttäjän erityiseksi mieltymykseksi.

2. **Poimia ja tiivistää**: Tiivistää keskustelusta olennainen opittu asia tai mieltymys.

3. **Tallentaa tiedot tietämyskantaaan**: Säilyttää poimitut tiedot, usein vektoritietokannassa, jotta niitä voidaan hakea myöhemmin.

4. **Täydentää tulevia kyselyjä**: Kun käyttäjä aloittaa uuden kyselyn, tietämysagentti hakee olennaiset tallennetut tiedot ja lisää ne käyttäjän kehotteeseen antaen ensisijaiselle agentille tärkeää kontekstia (RAGin tapaan).

### Muistin optimointi

• **Viiveen hallinta**: Käyttäjän vuorovaikutuksen hidastumisen välttämiseksi voidaan aluksi käyttää edullisempaa ja nopeampaa mallia tarkistamaan nopeasti, kannattaako tieto tallentaa tai hakea. Monimutkaisempaa poiminta-/tai hakuprosessia käytetään vain tarvittaessa.

• **Tietämyskannan ylläpito**: Kasvavan tietämyskannan harvemmin käytetyt tiedot voidaan siirtää ”kylmäsäilytykseen” kustannusten hallitsemiseksi.

## Onko sinulla lisää kysymyksiä agentin muistista?

Liity palveluun [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ja tapaa muita oppijoita, osallistu päivystysaikoihin ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.
## Edellinen oppitunti

[Kontekstin suunnittelu tekoälyagenteille](../12-context-engineering/README.md)

## Seuraava oppitunti

[Tutustu Microsoft Agent Frameworkiin](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->