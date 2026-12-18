[![Näin suunnittelet hyviä tekoälyagentteja](../../../translated_images/fi/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_
# Tekoälyagenttien suunnitteluperiaatteet

## Johdanto

Tekoälyagenttisten järjestelmien rakentamista voi lähestyä monella tavalla. Koska monitulkintaisuus on generatiivisen tekoälyn suunnittelussa ominaisuus eikä virhe, insinöörien on joskus vaikea tietää, mistä edes aloittaa. Olemme luoneet joukon ihmiskeskeisiä UX-suunnitteluperiaatteita, joiden avulla kehittäjät voivat rakentaa asiakaskeskeisiä agenttisia järjestelmiä liiketoiminnan tarpeisiin. Nämä suunnitteluperiaatteet eivät ole määräävä arkkitehtuuri, vaan lähtökohta tiimeille, jotka määrittelevät ja kehittävät agenttikokemuksia.

Yleisesti ottaen agenttien tulisi:

- laajentaa ja vahvistaa ihmisten kykyjä (ideointi, ongelmanratkaisu, automaatio jne.)
- täyttää tiedonaukkoja (auttaa minua perehtymään tietämysalueisiin, kääntämiseen jne.)
- helpottaa ja tukea yhteistyötä tavoilla, joilla me yksilöinä haluamme työskennellä muiden kanssa
- auttaa meitä kehittymään paremmiksi versioiksi itsestämme (esim. elämänvalmentaja/tehtävien ohjaaja, joka auttaa meitä oppimaan tunteiden säätelyä ja tietoisuustaitoja sekä vahvistamaan palautumiskykyämme jne.)

## Tässä oppitunnissa käsitellään

- Mitä agenttisen suunnittelun periaatteet ovat
- Millaisia ohjeita näiden suunnitteluperiaatteiden toteuttamiseen on
- Esimerkkejä suunnitteluperiaatteiden käytöstä

## Oppimistavoitteet

Oppitunnin suoritettuasi osaat:

1. selittää, mitä agenttisen suunnittelun periaatteet ovat
2. selittää agenttisen suunnittelun periaatteiden käyttöä koskevat ohjeet
3. ymmärtää, miten agentti rakennetaan agenttisen suunnittelun periaatteiden avulla

## Agenttisen suunnittelun periaatteet

![Agenttisen suunnittelun periaatteet](../../../translated_images/fi/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agentin (tila)

Tämä on ympäristö, jossa agentti toimii. Nämä periaatteet ohjaavat agenttien suunnittelua niin, että ne toimivat fyysisessä ja digitaalisessa maailmassa.

- **Yhdistä, älä korvaa** – auta ihmisiä löytämään toisensa, tapahtumia ja käytännössä hyödynnettävää tietoa yhteistyön ja yhteyksien mahdollistamiseksi.
- Agentit yhdistävät tapahtumia, tietoa ja ihmisiä.
- Agentit tuovat ihmisiä lähemmäs toisiaan. Niitä ei ole suunniteltu korvaamaan ihmisiä tai vähättelemään heitä.
- **Helposti saatavilla, mutta toisinaan huomaamaton** – agentti toimii suurelta osin taustalla ja antaa meille vihjeitä vain silloin, kun se on olennaista ja tarkoituksenmukaista.
  - Agentti on helposti löydettävissä ja valtuutettujen käyttäjien käytettävissä millä tahansa laitteella tai alustalla.
  - Agentti tukee monimuotoisia syötteitä ja tulosteita (ääni, puhe, teksti jne.).
  - Agentti voi siirtyä saumattomasti etualan ja taustan sekä ennakoivan ja reaktiivisen toiminnan välillä sen mukaan, mitä se havaitsee käyttäjän tarpeista.
  - Agentti voi toimia huomaamattomasti, mutta sen taustalla tapahtuva toimintapolku ja yhteistyö muiden agenttien kanssa ovat käyttäjälle läpinäkyviä ja käyttäjän hallittavissa.

### Agentin (aika)

Tämä kuvaa sitä, miten agentti toimii ajan mittaan. Nämä periaatteet ohjaavat sellaisten agenttien suunnittelua, jotka toimivat menneisyydessä, nykyhetkessä ja tulevaisuudessa.

- **Menneisyys**: Historian tarkastelu, joka huomioi sekä tilan että kontekstin.
  - Agentti tarjoaa osuvampia tuloksia analysoimalla monipuolisempaa historiatietoa, ei vain tapahtumaa, ihmisiä tai tiloja.
  - Agentti luo yhteyksiä menneiden tapahtumien välille ja tarkastelee aktiivisesti muistoja, jotta se voi osallistua nykyisiin tilanteisiin.
- **Nykyhetki**: Enemmän ohjaamista, vähemmän ilmoittamista.
  - Agentti edustaa kokonaisvaltaista tapaa olla vuorovaikutuksessa ihmisten kanssa. Tapahtuman sattuessa agentti menee staattista ilmoitusta tai muuta muodollisuutta pidemmälle. Se voi yksinkertaistaa työnkulkuja tai luoda dynaamisesti vihjeitä, jotka suuntaavat käyttäjän huomion oikealla hetkellä.
  - Agentti välittää tietoa tilanneympäristön sekä sosiaalisten ja kulttuuristen muutosten perusteella ja mukauttaa sen käyttäjän aikomuksiin.
  - Agentin vuorovaikutus voi edetä vähitellen ja kehittyä/monimutkaisemmaksi, jotta käyttäjien toimintakyky vahvistuu pitkällä aikavälillä.
- **Tulevaisuus**: Mukautuminen ja kehittyminen.
  - Agentti mukautuu erilaisiin laitteisiin, alustoihin ja vuorovaikutustapoihin.
  - Agentti mukautuu käyttäjän toimintatapaan ja esteettömyystarpeisiin, ja sitä voi vapaasti mukauttaa.
  - Agentti muotoutuu jatkuvassa vuorovaikutuksessa käyttäjän kanssa ja kehittyy sen myötä.

### Agentin (ydin)

Nämä ovat agentin suunnittelun keskeiset ydinelementit.

- **Hyväksy epävarmuus mutta rakenna luottamusta**.
  - Agenttiin liittyy odotetusti tiettyä epävarmuutta. Epävarmuus on agenttien suunnittelun keskeinen osa.
  - Luottamus ja läpinäkyvyys ovat agenttien suunnittelun perustana.
  - Ihmiset hallitsevat sitä, milloin agentti on käytössä/tai pois käytöstä, ja agentin tila näkyy selvästi koko ajan.

## Näiden periaatteiden toteuttamista koskevat ohjeet

Kun sovellat edellä mainittuja suunnitteluperiaatteita, noudata seuraavia ohjeita:

1. **Läpinäkyvyys**: Kerro käyttäjälle, että tekoäly on käytössä ja miten se toimii (mukaan lukien aiemmat toiminnot), sekä miten antaa palautetta ja muokata järjestelmää.
2. **Hallinta**: Anna käyttäjän mukauttaa järjestelmää, määrittää asetuksia ja personoida sitä sekä hallita järjestelmää ja sen ominaisuuksia (mukaan lukien mahdollisuus unohtaa).
3. **Johdonmukaisuus**: Tavoittele johdonmukaisia, monimuotoisia kokemuksia eri laitteilla ja päätepisteissä. Käytä tuttuja käyttöliittymän/ja käyttökokemuksen elementtejä aina kun mahdollista (esim. mikrofonikuvaketta puhevuorovaikutusta varten) ja vähennä asiakkaan kognitiivista kuormitusta mahdollisimman paljon (esim. pyri ytimekkäisiin vastauksiin, visuaalisiin apuvälineisiin ja ”Lisätietoja”-sisältöön).

## Matka-agentin suunnittelu näiden periaatteiden ja ohjeiden avulla

Kuvittele suunnittelevasi matka-agenttia. Näin voisit soveltaa suunnitteluperiaatteita ja ohjeita:

1. **Läpinäkyvyys** – Kerro käyttäjälle, että matka-agentti on tekoälypohjainen agentti. Anna perusohjeet aloittamiseen (esim. ”Hei”-viesti ja esimerkkikehotteet). Dokumentoi tämä selkeästi tuotesivulla. Näytä luettelo kehotteista, joita käyttäjä on aiemmin esittänyt. Kerro selkeästi, miten palautetta annetaan (peukku ylös- ja alas-painikkeet, palautteen lähetyspainike jne.). Kerro selkeästi, onko agentin käytössä tai aihealueissa rajoituksia.
2. **Hallinta** – Varmista, että käyttäjä tietää, miten agenttia voi muokata sen luomisen jälkeen esimerkiksi System Prompt -kehotteen avulla. Anna käyttäjän valita agentin vastausten yksityiskohtaisuus, kirjoitustyyli ja aiheet, joista agentin ei pidä puhua. Anna käyttäjän tarkastella ja poistaa siihen liittyviä tiedostoja tai tietoja, kehotteita ja aiempia keskusteluja.
3. **Johdonmukaisuus** – Varmista, että kehotteen jakamisen, tiedoston tai valokuvan lisäämisen sekä henkilön tai asian merkitsemisen kuvakkeet ovat vakiintuneita ja tunnistettavia. Käytä paperiliitinkuvaketta osoittamaan tiedoston lataamista/agentin kanssa ja kuvakuvaketta osoittamaan kuvan lataamista.

## Esimerkkikoodit

Käytä samaa CLI-kirjautumista, Foundry-projektia ja mallin käyttöönottoa kuin oppitunneissa 01 ja 02. Jos ilmenee tunnistetietovirhe, tarkista [vuokraaja, tilaus ja projektin rooli](../00-course-setup/README.md#verify-your-setup) ennen tilien vaihtamista.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Onko sinulla lisää kysymyksiä tekoälyagenttien suunnittelumalleista?

Liity palvelimelle [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) tavataksesi muita oppijoita, osallistuaksesi vastaanottoajoille ja saadaksesi vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://openai.com" target="_blank">Agenttisten tekoälyjärjestelmien hallintakäytännöt | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit -projekti – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Vastuullisen tekoälyn työkalupakki</a>

## Edellinen oppitunti

[Tutustuminen agenttikehyksiin](../02-explore-agentic-frameworks/README.md)

## Seuraava oppitunti

[Työkalujen käytön suunnittelumalli](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->