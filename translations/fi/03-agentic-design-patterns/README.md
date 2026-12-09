[![Näin suunnittelet hyviä tekoälyagentteja](../../../translated_images/fi/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_
# Tekoälyagenttien suunnitteluperiaatteet

## Johdanto

Tekoälyagenttisten järjestelmien rakentamista voi lähestyä monella tavalla. Koska monitulkintaisuus on generatiivisen tekoälyn suunnittelussa ominaisuus eikä virhe, insinöörien on joskus vaikea tietää, mistä edes aloittaa. Olemme luoneet joukon ihmiskeskeisiä UX-suunnitteluperiaatteita, joiden avulla kehittäjät voivat rakentaa asiakaskeskeisiä agenttisia järjestelmiä liiketoiminnan tarpeisiin. Nämä suunnitteluperiaatteet eivät ole määräävä arkkitehtuuri vaan lähtökohta tiimeille, jotka määrittelevät ja rakentavat agenttikokemuksia.

Yleisesti agenttien tulisi:

- Laajentaa ja skaalata ihmisten kykyjä (ideointi, ongelmanratkaisu, automatisointi jne.)
- Täyttää tietämyksen aukkoja (auttaa pääsemään ajan tasalle tietämysalueilla, kääntämisessä jne.)
- Helpottaa yhteistyötä ja tukea sitä tavoilla, joilla me yksilöinä haluamme työskennellä muiden kanssa
- Auttaa meitä kehittymään paremmiksi versioiksi itsestämme (esim. elämänvalmentaja/tehtävien valvoja, joka auttaa meitä oppimaan tunteiden säätelyä ja tietoisuustaitoja, kehittämään joustavuutta jne.)

## Tämä oppitunti käsittelee

- Mitä agenttisen suunnittelun periaatteet ovat
- Mitä ohjeita näiden suunnitteluperiaatteiden toteuttamisessa kannattaa noudattaa
- Esimerkkejä suunnitteluperiaatteiden käytöstä

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

1. Selittää, mitä agenttisen suunnittelun periaatteet ovat
2. Selittää agenttisen suunnittelun periaatteiden käyttöä koskevat ohjeet
3. Ymmärtää, miten agentti rakennetaan agenttisen suunnittelun periaatteiden mukaisesti

## Agenttisen suunnittelun periaatteet

![Agenttisen suunnittelun periaatteet](../../../translated_images/fi/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agentti (tila)

Tämä on ympäristö, jossa agentti toimii. Nämä periaatteet ohjaavat sitä, miten suunnittelemme agentteja toimimaan fyysisissä ja digitaalisissa maailmoissa.

- **Yhdistäminen, ei eristäminen** – auta yhdistämään ihmisiä toisiin ihmisiin, tapahtumiin ja hyödynnettävissä olevaan tietoon yhteistyön ja yhteyksien mahdollistamiseksi.
- Agentit auttavat yhdistämään tapahtumia, tietoa ja ihmisiä.
- Agentit tuovat ihmisiä lähemmäs toisiaan. Niitä ei ole suunniteltu korvaamaan tai vähättelemään ihmisiä.
- **Helposti käytettävissä mutta toisinaan näkymättömissä** – agentti toimii pääosin taustalla ja muistuttaa meitä vain silloin, kun se on olennaista ja asianmukaista.
  - Valtuutetut käyttäjät löytävät agentin helposti ja voivat käyttää sitä millä tahansa laitteella tai alustalla.
  - Agentti tukee monimuotoisia syötteitä ja tulosteita (ääni, puhe, teksti jne.).
  - Agentti voi siirtyä saumattomasti etualan ja taustan sekä ennakoivan ja reagoivan toiminnan välillä sen mukaan, millaisia tarpeita se havaitsee käyttäjällä.
  - Agentti voi toimia näkymättömässä muodossa, mutta sen taustaprosessien kulku ja yhteistyö muiden agenttien kanssa ovat käyttäjälle läpinäkyviä ja käyttäjän hallittavissa.

### Agentti (aika)

Tämä kuvaa sitä, miten agentti toimii ajan kuluessa. Nämä periaatteet ohjaavat sitä, miten suunnittelemme menneisyyteen, nykyhetkeen ja tulevaisuuteen liittyvien agenttien toimintaa.

- **Menneisyys**: historian tarkastelu sekä tilan että kontekstin huomioiden.
  - Agentti antaa osuvampia tuloksia analysoimalla kattavampia historiatietoja, jotka eivät rajoitu vain tapahtumiin, ihmisiin tai tiloihin.
  - Agentti muodostaa yhteyksiä menneiden tapahtumien välille ja tarkastelee aktiivisesti muistiinpanoja voidakseen käsitellä nykytilanteita.
- **Nykyhetki**: muistuttaminen pelkän ilmoittamisen sijaan.
  - Agentti tarjoaa kattavan tavan olla vuorovaikutuksessa ihmisten kanssa. Tapahtuman sattuessa agentti tekee enemmän kuin näyttää staattisen ilmoituksen tai muun muodollisen viestin. Agentti voi sujuvoittaa toimintaketjuja tai luoda dynaamisesti vihjeitä, jotka ohjaavat käyttäjän huomion oikeaan asiaan oikealla hetkellä.
  - Agentti tarjoaa tietoa kontekstuaalisen ympäristön sekä sosiaalisten ja kulttuuristen muutosten perusteella ja räätälöi sen käyttäjän tarkoituksen mukaan.
  - Agentin kanssa voi olla vuorovaikutuksessa asteittain, ja vuorovaikutus voi kehittyä tai monimutkaistua ajan myötä käyttäjien kyvykkyyden vahvistamiseksi.
- **Tulevaisuus**: mukautuminen ja kehittyminen.
  - Agentti mukautuu erilaisiin laitteisiin, alustoihin ja toimintatapoihin.
  - Agentti mukautuu käyttäjän toimintaan ja saavutettavuustarpeisiin, ja sitä voi mukauttaa vapaasti.
  - Agentti muotoutuu ja kehittyy jatkuvan käyttäjävuorovaikutuksen kautta.

### Agentti (ydin)

Nämä ovat agentin suunnittelun keskeisiä osatekijöitä.

- **Hyväksy epävarmuus mutta rakenna luottamusta**.
  - Agentin odotetaan olevan jossain määrin epävarma. Epävarmuus on agentin suunnittelun keskeinen osa.
  - Luottamus ja läpinäkyvyys ovat agentin suunnittelun perustekijöitä.
  - Ihmiset päättävät, milloin agentti on päällä tai pois päältä, ja agentin tila näkyy selvästi koko ajan.

## Näiden periaatteiden toteuttamista koskevat ohjeet

Kun sovellat edellä esitettyjä suunnitteluperiaatteita, noudata seuraavia ohjeita:

1. **Läpinäkyvyys**: Kerro käyttäjälle, että tekoälyä käytetään, miten se toimii (myös aiemmat toiminnot) sekä miten järjestelmälle voi antaa palautetta ja miten sitä voi muokata.
2. **Hallinta**: Anna käyttäjälle mahdollisuus mukauttaa järjestelmää, määrittää asetuksia ja personoida sitä sekä hallita järjestelmää ja sen ominaisuuksia (mukaan lukien mahdollisuus unohtamiseen).
3. **Johdonmukaisuus**: Pyri tarjoamaan johdonmukaisia monimuotoisia kokemuksia eri laitteilla ja päätepisteissä. Käytä mahdollisuuksien mukaan tuttuja käyttöliittymä- ja käyttökokemuselementtejä (esim. mikrofonikuvaketta äänivuorovaikutukseen) ja kevennä asiakkaan kognitiivista kuormaa mahdollisimman paljon (esim. pyri antamaan ytimekkäitä vastauksia, käyttämään visuaalisia apuvälineitä ja tarjoamaan ”Lue lisää” -sisältöä).

## Matkailuagentin suunnittelu näitä periaatteita ja ohjeita käyttäen

Kuvittele, että suunnittelet matkailuagenttia. Näin voit soveltaa suunnitteluperiaatteita ja ohjeita:

1. **Läpinäkyvyys** – Kerro käyttäjälle, että matkailuagentti on tekoälypohjainen agentti. Anna perusohjeet aloittamiseen (esim. ”Hei”-viesti ja esimerkkikehotteita). Dokumentoi nämä asiat selkeästi tuotesivulla. Näytä luettelo kehotteista, joita käyttäjä on aiemmin esittänyt. Kerro selkeästi, miten palautetta voi antaa (peukku ylös- ja alas -painikkeet, Lähetä palautetta -painike jne.). Ilmaise selkeästi, onko agentin käytölle tai aiheille rajoituksia.
2. **Hallinta** – Varmista, että käyttäjälle on selvää, miten agenttia voi muokata sen luomisen jälkeen esimerkiksi järjestelmäkehotteella. Anna käyttäjän valita, kuinka yksityiskohtainen agentti on, millainen sen kirjoitustyyli on ja mistä asioista agentin ei pidä puhua. Anna käyttäjän tarkastella ja poistaa agenttiin liittyviä tiedostoja tai tietoja, kehotteita ja aiempia keskusteluja.
3. **Johdonmukaisuus** – Varmista, että Jaa kehote-, lisää tiedosto tai valokuva- ja merkitse henkilö tai asia -kuvakkeet ovat vakiintuneita ja helposti tunnistettavia. Käytä paperiliitinkuvaketta ilmaisemaan tiedoston lataamista tai jakamista agentin kanssa ja kuvaketta ilmaisemaan kuvan lataamista.

## Esimerkkikoodit

Käytä samaa CLI-kirjautumista, Foundry-projektia ja mallin käyttöönottoa kuin oppitunneilla 01 ja 02. Jos tunnistetietoihin liittyy virhe, tarkista [vuokraajan, tilauksen ja projektin rooli](../00-course-setup/README.md#verify-your-setup) ennen tilien vaihtamista.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Lisää kysyttävää tekoälyagenttien suunnittelumalleista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D), niin voit tavata muita oppijoita, osallistua avoimiin vastaanottoaikoihin ja saada vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://openai.com" target="_blank">Agenttisten tekoälyjärjestelmien hallintakäytännöt | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit -projekti – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Vastuullisen tekoälyn työkalupakki</a>

## Edellinen oppitunti

[Agenttikehysten tarkastelu](../02-explore-agentic-frameworks/README.md)

## Seuraava oppitunti

[Työkalujen käytön suunnittelumalli](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->