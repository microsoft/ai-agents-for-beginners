[Katso oppitunnin video: Tekoälyagenttien suojaaminen kryptografisilla kuiteilla](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Microsoftin sisältötiimi lisää oppitunnin videon ja pikkukuvan yhdistämisen jälkeen oppitunnin 14 mukaisesti / 15-mallia noudattaen.)_

# Tekoälyagenttien suojaaminen kryptografisilla kuiteilla

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Miksi tekoälyagenttien auditointijäljet ovat tärkeitä vaatimustenmukaisuuden, virheenkorjauksen ja luottamuksen kannalta.
- Mikä kryptografinen kuitti on ja miten se eroaa allekirjoittamattomasta lokimerkinnästä.
- Miten agentin työkalukutsulle tuotetaan allekirjoitettu kuitti tavallisella Pythonilla.
- Miten kuitti tarkistetaan offline-tilassa ja miten peukalointi havaitaan.
- Miten kuitit ketjutetaan niin, että yhden poistaminen tai järjestyksen muuttaminen rikkoo ketjun.
- Mitä kuitit todistavat ja mitä ne nimenomaisesti eivät todista.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Tunnistaa virhetilanteet, jotka tekevät agentin toimien kryptografisesta alkuperän todentamisesta tarpeellista.
- Tuottaa Ed25519-allekirjoitetun kuitin kanonisen JSON-sisällön alle.
- Tarkistaa kuitin itsenäisesti käyttämällä vain allekirjoittajan julkista avainta.
- Havaita peukaloinnin suorittamalla tarkistuksen uudelleen muokatulle kuitille.
- Muodostaa kuittien hajautusketjun ja selittää, miksi sillä on merkitystä.
- Tunnistaa, mitä kuitit todistavat: (attribuution, eheyden ja järjestyksen) ja mitä ne eivät todista: (toiminnan oikeellisuutta tai käytännön asianmukaisuutta).

## Ongelma: agenttisi auditointijälki

Kuvittele, että olet ottanut käyttöön tekoälyagentin Contoso Travelilla. Agentti lukee asiakkaiden pyyntöjä, hakee vaihtoehtoja lentoyhtiön rajapinnasta ja varaa paikkoja asiakkaan puolesta. Viime neljänneksellä agentti käsitteli 50 000 varausta.

Tänään paikalle saapuu tilintarkastaja. Hän esittää yksinkertaisen kysymyksen: ”Näytä, mitä agenttisi teki.”

Luovutat lokitiedostosi. Tilintarkastaja katsoo niitä ja esittää vaikeamman kysymyksen: ”Mistä tiedän, ettei näitä lokeja ole muokattu?”

Tämä on auditointijäljen ongelma. Useimmat agenttien käyttöönotot perustuvat nykyään seuraaviin:

- **Sovelluslokit**: agentin itsensä kirjoittamia, ja kuka tahansa tiedostojärjestelmän käyttöoikeuden saanut voi muokata niitä.
- **Pilvipalveluiden lokituspalvelut**: alustatasolla peukaloinnin havaitsevia, mutta vain, jos tilintarkastaja luottaa alustan ylläpitäjään.
- **Tietokannan tapahtumalokit**: soveltuvat hyvin tietokantamuutoksiin, mutta eivät mielivaltaisiin työkalukutsuihin.

Mikään näistä ei pysty vastaamaan tilintarkastajan kysymykseen vaatimatta, että tilintarkastaja luottaa johonkuhun: (sinuun, pilvipalveluntarjoajaasi tai tietokantatoimittajaasi). Sisäisessä käytössä tällainen luottamus on usein hyväksyttävää. Säännellyissä käyttötapauksissa (kuten rahoitusalalla, terveydenhuollossa tai muussa EU:n tekoälysäädöksen piiriin kuuluvassa toiminnassa)se ei ole.

Kryptografiset kuitit rajaavat tätä ongelmaa tekemällä allekirjoitetusta lausumasta itsenäisesti
todennettavan. Tilintarkastaja tarvitsee silti muun kuin itse kuitin tarjoaman syyn luottaa allekirjoitusavaimeen ja
lausuman tuottaneeseen komponenttiin. Kuittiin sisällytetty avain todistaa sisäisen johdonmukaisuuden,
ei myöntäjän henkilöllisyyttä eikä sitä, missä valvonta toteutettiin.

## Mikä on kryptografinen kuitti?

Kuitti on JSON-objekti, johon kirjataan agentin tekemä toiminta ja joka allekirjoitetaan digitaalisella allekirjoituksella.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Yksinkertainen kuitti näyttää tältä:

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Kolme ominaisuutta hoitaa varsinaisen työn:

1. **Allekirjoitus**. Agentin yhdyskäytävä allekirjoittaa kuitin Ed25519-yksityisavaimella. Kuka tahansa vastaavan julkisen avaimen haltija voi tarkistaa allekirjoituksen offline-tilassa. Allekirjoitukseen luottavan osapuolen on kiinnitettävä avain luotetusti tai haettava se kuitin ulkopuolisesta luotetusta rekisteristä. Minkä tahansa allekirjoitetun kentän peukalointi mitätöi allekirjoituksen.

2. **Kanoninen koodaus**. Ennen allekirjoittamista kuitti sarjoitetaan JSON Canonicalization Scheme -määrityksen mukaisesti (JCS, RFC 8785). Näin varmistetaan, että kaksi samaa loogista kuittia tuottavaa toteutusta tuottaa tavutasolla identtisen tuloksen. Ilman kanonisointia eri JSON-sarjoittimet tuottaisivat samalle sisällölle erilaiset allekirjoitukset.

3. **Hajautusketjutus**. Kenttä `previous_receipt_hash` linkittää jokaisen kuitin sitä edeltävään kuittiin. Kuitin poistaminen tai siirtäminen toiseen kohtaan rikkoo esitetyn järjestyksen. Katkaisun tai allekirjoittajan hallitseman uudelleenkirjoituksen havaitseminen edellyttää lisäksi kiinnitettyä ketjun nykyistä päätä, riippumattomasti varmennettua tarkistuspistettä tai todennettua koko joukon sitoumusta.

Yhdessä nämä ominaisuudet tarjoavat kolme takeita:

- **Avaimeen yhdistetty attribuutio**: tämä avain allekirjoitti tämän sisällön. Organisaation tai henkilön tunnistaminen edellyttää luotettua avainkytköstä.
- **Eheys**: sisältöä ei ole muutettu allekirjoittamisen jälkeen.
- **Järjestys todennetussa sarjassa**: tämä kuitti linkittyy edeltävään kuittiin.

## Kuitin tuottaminen Pythonilla

Kuitin tuottamiseen ei tarvita erityistä kirjastoa. Salausprimitiivejä on laajalti saatavilla, ja logiikka vaatii vain muutamia kymmeniä rivejä Pythonia.

Käytännön harjoituksissa, jotka ovat `code_samples/18-signed-receipts.ipynb` käydään läpi koko työnkulku. Versionhallinnassa oleva `code_samples/18-signed-receipts.execution-receipt.json` tallentaa viimeisimmän puhtaan suorituksen tarkan muistikirjan tiivisteen, Python-ympäristön, solujen määrän ja tarkistukset muuttamatta oppitunnin tallennettuja tuloksia. Yhteenveto:

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

Siinä on koko allekirjoitusprosessi. Muistikirjan harjoituksissa käydään läpi jokainen vaihe.

## Kuitin tarkistaminen ja peukaloinnin havaitseminen

Tarkistaminen on käänteinen toiminto:

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Tämä funktio ottaa vastaan kuitin ja myöntäjän julkisen avaimen ja palauttaa `True` jos allekirjoitus on kelvollinen, ja `False` muussa tapauksessa, myös silloin kun syöte on virheellinen. Verkkokutsua tai tarkistuspalvelua ei tarvita: kun sinulla on myöntäjän avain, tarkistus tehdään kokonaan paikallisesti ja offline-tilassa. Tarvitset kuitenkin avaimen, joka on saatu jostakin muualta kuin itse kuitista.

Muistikirjassa käydään läpi peukaloinnin havaitseminen käytännössä:

1. Tuotetaan kelvollinen kuitti ja varmistetaan, että sen tarkistus onnistuu.
2. Muutetaan yksi tavu kentässä `tool_args_hash` .
3. Suoritetaan tarkistus uudelleen ja nähdään sen epäonnistuvan.
4. Peukaloidaan uudelleen, mutta tällä kertaa allekirjoitetaan kuitti uudelleen hyökkääjän luomalla avaimella ja sisällytetään tämä avain kuittiin.

Vaihe 4 on se, jota kannattaa pohtia. Kuitti on sisäisesti johdonmukainen: sen allekirjoitus on aito sen sisällölle ja sen sisältämälle avaimelle, joten tarkistus onnistuu kuitin sisällä olevaa avainta vasten. Tarkistus epäonnistuu vasta, kun kuittia verrataan myöntäjän oikeaan avaimeen. Vaiheet 2 ja 3 havaitsevat hyökkääjän, joka ei vaivautunut allekirjoittamaan kuittia uudelleen; vaihe 4 havaitsee hyökkääjän, joka sen teki.

Tämä havainnollistaa käytännössä, että kuitit paljastavat peukaloinnin: allekirjoitetun kentän mikä tahansa muutos rikkoo allekirjoituksen, kunhan tarkistus tehdään avaimella, jota hyökkääjä ei ole toimittanut. Itse `signature` objekti ei kuulu allekirjoitettuihin tavuihin, minkä vuoksi tarkistuksessa käytettävän avaimen on oltava peräisin jostakin muualta kuin kuitista.

## Kuittien ketjuttaminen monivaiheisissa agenteissa

Yksi allekirjoitettu kuitti suojaa yhtä toimintoa. Kuittiketju suojaa toimintojen sarjaa.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Jokainen kuitti sisältää sitä edeltävän kuitin tiivisteen. Poistaakseen kuitin 2 huomaamatta hyökkääjän pitäisi joko:

- muokata kuitin 3 kenttää `previous_receipt_hash` , jolloin (kuitin 3 allekirjoitus rikkoutuu), TAI
- väärentää uusi allekirjoitus muokatulle kuitille 3 (, mikä edellyttää agentin yksityisavainta).

Jos yksityisavain on laitteiston suojaamassa avainsäilössä ja tarkistajat tarkistavat jokaisen kuitin itsenäisesti saadulla myöntäjän julkisella avaimella (esimerkiksi julkaistulla JWK Setillä tai kiinnitetyllä asetusarvolla), kumpikaan hyökkäys ei onnistu huomaamatta. Avaimen julkaiseminen kunkin kuitin sisällä ei riitä: hyökkääjä voi allekirjoittaa kuitin uudelleen omalla avaimellaan ja sisällyttää sen kuitin sisään, mikä on harhaanjohtava esimerkki `04_resigned_receipt.json`.

Muistikirjassa käydään läpi seuraavat asiat:

1. Muodostetaan kolmen kuitin ketju.
2. Tarkistetaan, että kunkin kuitin `previous_receipt_hash` vastaa sitä edeltävän kuitin todellista tiivistettä.
3. Peukaloidaan yhtä ketjun keskellä olevaa kuittia ja nähdään, että ketju katkeaa juuri siinä kohdassa.

Näin tuotetaan auditointijälki, jonka ulkopuolinen tilintarkastaja voi tarkistaa omilla
kiinnitetyillä myöntäjäavaimillaan ja ketjun tarkistuspisteillään luottamatta muokattavissa olevaan lokivarastoon.

## Mitä kuitit todistavat (ja mitä ne eivät todista)

Tämä on oppitunnin tärkein osio. Kuitit ovat tehokkaita, mutta niiden teho on rajallinen.

**Kuitit todistavat kolme asiaa:**

1. **Attribuutio**: tietty avain allekirjoitti tietyn sisältökuorman.
2. **Eheys**: sisältökuormaa ei ole muutettu allekirjoittamisen jälkeen.
3. **Järjestys esitetyssä, todennetussa sarjassa**: tämä kuitti linkittyy edeltävään kuittiin.

**Kuitit EIVÄT todista:**

1. **Oikeellisuutta**: sitä, että agentin toiminta oli oikea. Kuitti voidaan allekirjoittaa väärälle vastaukselle yhtä vaivattomasti kuin oikealle vastaukselle.
2. **Käytäntöjen noudattamista**: sitä, että käytäntö, johon viitataan `policy_id` olisi todella arvioitu tai että se olisi sallinut tämän toiminnan, jos sitä olisi tarkistettu. Kuitti tallentaa sen, mitä väitettiin, ei sitä, mitä valvottiin.
3. **Avaimeen liittyvää henkilöllisyyttä laajemmin**: kuitti sanoo: ”Tämä avain allekirjoitti tämän sisällön.” Se ei sano: ”Tämä henkilö hyväksyi tämän.” Avaimen yhdistäminen henkilöön tai organisaatioon edellyttää erillistä henkilöllisyydenhallinnan infrastruktuuria (kuten hakemistoa tai julkisten avainten rekisteriä.).
4. **Syötteiden totuudenmukaisuutta**: jos agentti saa manipuloidun kehotteen ja toimii sen perusteella, kuitti tallentaa toiminnan täsmällisesti. Kuitit syntyvät syötteiden tarkistuksen jälkeen, eivätkä ne korvaa sitä.
5. **Suoritusta tai todellisia vaikutuksia**: kutsun jälkeinen kuitti kirjaa, mitä sen myöntäjä väittää tapahtuneen. Tapahtuman toteutumisen todistaminen tai ulkoisen vaikutuksen täsmäyttäminen edellyttää näyttöä varsinaiselta suorittajalta tai palveluntarjoajan rajapinnasta.
6. **Kattavuutta**: kuitin puuttuminen voi tarkoittaa, että toiminta estettiin, jätettiin pois, katosi tai sitä ei instrumentoinnin avulla kirjattu. Puuttumisesta tulee näyttöä vain todennetun, suljetun joukon sisällä.
7. **Luotettua aikaa**: allekirjoitettu aikaleima todistaa, että allekirjoittaja sisällytti kyseisen arvon, ei sitä, että arvo oli oikea. Luotettu aika edellyttää erillistä aikapalvelua tai varmennettua tarkistuspistettä.

**Kuitissa oleva avain ei ole se avain, jolla tarkistat kuitin.** Tämä seuraa kohdasta 3, ja juuri tässä kohtaa eron on vaikutettava koodiisi eikä vain ymmärrykseesi. Yllä olevassa esimerkissä oleva `public_key` on mukana, jotta esimerkki olisi itsenäinen. Tarkistaja ei saa koskaan luottaa siihen. Kuka tahansa voi ottaa kuitin, muokata sitä, allekirjoittaa sen itse luomallaan avaimella ja sisällyttää kyseisen avaimen kuittiin; näin saatu kuitti läpäisee tarkistuksen täydellisesti itseään vasten. Tämä on harhaanjohtava esimerkki `04_resigned_receipt.json` kohdassa `sample_receipts/`ja siksi `verify_receipt` yllä oleva funktio saa avaimen argumenttina sen sijaan, että lukisi sen kuitista. Hanki myöntäjän avain erikseen, esimerkiksi alla olevasta tuotantokäytön tarkistuslistan JWK Setistä tai muusta ennalta kiinnittämästäsi luottamusankkurista, ja suorita tarkistus sitä vasten. Allekirjoituksen tarkistaminen samalla kirjekuorella saapuneella avaimella todistaa vain, että kirjekuori on sisäisesti johdonmukainen.

Tämä raja on tärkeä kahdesta syystä:

- Se kertoo, mihin kuitit sopivat: tekemään agentin toiminnasta auditoitavaa ja peukaloinnin havaittavaa myös organisaatiorajojen yli.
- Se kertoo, mitä lisäkerroksia yhä tarvitset: syötteiden tarkistusta (oppitunti 6), käytäntöjen noudattamisen valvontaa (jota käsitellään lyhyesti alla)ja henkilöllisyydenhallinnan infrastruktuuria (joka ei kuulu tämän oppitunnin aihepiiriin).

Yleinen virhe on olettaa, että ”meillä on kuitit” tarkoittaa ”toimintaamme ohjataan”. Näin ei ole. Kuitit ovat perusta. Hallintamalli on järjestelmä, jonka rakennat sen päälle.

## Hyväksyjän allekirjoituksen sitominen täsmälliseen toimintaan

Yllä oleva kohta 3 ansaitsee oman osionsa: toimintakuitti sanoo ”tämä avain allekirjoitti tämän sisällön”, ei koskaan ”ihminen hyväksyi tämän”. Suuririskisissä toimissa (kuten hyvityksissä, poistamisissa tai tilisiirroissa), erillinen hyväksyjän allekirjoitus voi sitoa hyväksynnän täsmälliseen toimintaan. Avaimen yhdistäminen ihmiseen ja ihmisen läsnäolon tarkistaminen ovat edelleen erillisiä vastuualueita.

Jatkomuistikirja `code_samples/human-authorization-receipts.ipynb` lisää toisen kuittityypin, `human.approval.v1`samaan kirjekuorimuotoon kuin oppitunnin kuitit (tyypitetyn sisältökuorman, joka allekirjoitetaan Ed25519:llä sen kanonisten JCS-tavujen pohjalta; `signature` objekti on allekirjoitettujen tavujen ulkopuolella). Hyväksyjän avain allekirjoittaa **koko kanonisen toiminnon ja sen tiivisteen**; agentin avain allekirjoittaa väitteen, joka sisältää **saman toiminnon tiivisteen** sekä `parent_approval_ref`, hyväksynnän `receipt_hash` noudattaen samaa käytäntöä kuin yllä rakentamassasi `previous_receipt_hash` ketjussa. Yksi `verify_chain` tarkistaa molemmat artefaktit käyttäen **erillisiä kiinnitettyjä avainrekistereitä** (hyväksyjän avaimet ja agentin avaimet), joten koodipolku on yhteinen, mutta valtuudet eivät koskaan sekoitu.

Tällä saavutettava ominaisuus tarkasti ilmaistuna: *kiinnitetty hyväksyjän avain allekirjoitti juuri tämän
toiminnon, ja agentin avain allekirjoitti myöhemmin lausuman, joka sisältää saman toiminnon tiivisteen.*
Tämä on hyödyllistä näyttöä, mutta se ei yksin todista, että toiminto suoritettiin. Jotta
suorittaminen voidaan valvoa, täsmällinen hyväksyntä on myös varattava ja käytettävä vain kerran
varsinaisella suoritusrajapinnalla; tuntemattomiksi jäävien palveluntarjoajan tulosten on pysyttävä tuntemattomina sen sijaan, että pyyntöjä
yritettäisiin sokeasti uudelleen. Muistikirjan hylkäysesimerkit testaavat kuittiketjun kerrosta:

- peukalointia, hämmentynyttä sijaista, väärennettyjä avaimia kummallakin puolella sekä virheellistä syötettä;
- **vanhentunut valtuutus**: allekirjoitus, jonka tarkistus onnistuu mutta joka silti hylätään, koska käytäntöversio on muuttunut, hyväksyjän avain on poistettu kiinnitetystä rekisteristä tai hyväksyntä on vanhentunut ennen annettua tarkistusajankohtaa;
- **tiivisteen korvaaminen**: kelvollisesti allekirjoitettu toimintakuitti, joka viittaa *aitoihin* hyväksyntöihin, jotka sitovat *eri* kanoniseen toimintaan.

Jokainen virhe hylätään eri syystä, joten hylkäystä lukeva tilintarkastaja voi päätellä, onko valtuutus vanhentunut vai onko väitetty toiminta muuttunut. Tarkistus on vain luku -toiminto ja toistettavissa: se ei kuluta hyväksyntää eikä kutsu palveluntarjoajaa. Erillinen suorittaja tarvitsee pysyvän, atomisen uudelleentoiston eston sekä selkeät onnistumis-, epäonnistumis- ja epäselvän tuloksen tilat. Ihmisen hyväksyntää koskeva kuitti on tässä oppitunnissa määritelty opetuksellinen yhdistelmä, ei kuittityyppi, jonka määrittelee `draft-farley-acta-signed-receipts`.

## Tuotantokäytön viitteet

Tämän oppitunnin Python-koodi on tarkoituksella hyvin pelkistetty, jotta voit lukea jokaisen rivin ja ymmärtää tarkasti, mitä tapahtuu. Tuotantokäytössä sinulla on kaksi vaihtoehtoa:

1. **Rakenna suoraan kryptografisten primitiivien varaan.** Yllä näkemäsi 50 riviä riittävät moneen käyttötarkoitukseen. PyNaCl (Ed25519) ja `jcs` paketti (kanoniselle JSON-muodolle) ovat hyvin ylläpidettyjä ja auditoituja kirjastoja.

2. **Käytä tuotantokäyttöön tarkoitettua kuittikirjastoa.** Useat avoimen lähdekoodin projektit toteuttavat saman mallin lisäominaisuuksilla (avainten kierto, erävarmennus, JWK Set -jakelu, integraatio käytäntömoottoreihin):
   - Allekirjoitusputki käyttää itsenäisen IETF Internet-Draftin JCS- ja allekirjoituksen soveltamisalan käytäntöjä ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), versio 02). Tämän oppitunnin litteä opetuskäyttöön tarkoitettu kuitti eroaa luonnoksen `{payload, signature}` kirjekuoresta, eikä sitä esitetä vaatimustenmukaisena toteutuksena. Luonnoksessa julkaistaan yhteinen vaatimustenmukaisuustestisarja ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) toteutuksille, jotka käyttävät sen siirtomuotoa.
   - Microsoft Agent Governance Toolkit yhdistää kuitit Cedar-pohjaisiin käytäntöratkaisuihin; katso kyseisen repositorion Tutorial 33 -ohjeesta päästä päähän -esimerkki.
   - Paketit `protect-mcp` (npm) ja `@veritasacta/verify` (npm) tarjoavat Node-pohjaisen kuittien allekirjoitus- ja offline-varmennustoteutuksen, joka on tarkoitettu minkä tahansa MCP-palvelimen ympärille lisättäväksi väärentämisen paljastavan tarkastusketjun luomiseksi. Tähän sisältyy yhteisallekirjoitusta odottava työnkulku, jossa keskeytetty toiminto tuottaa toiminnon tiivisteeseen sidotun hyväksyntäkuittauksen (työpöytäkäytössä WebAuthn-pohjainen), eli sama hyväksyntäkuittausmalli kuin yllä olevassa ihmisen hyväksyntää käsittelevässä muistikirjassa.
   - SDK **[nobulex](https://github.com/arian-gogani/nobulex)** Python (`pip install nobulex`) tarjoaa saman Ed25519 + JCS -allekirjoitusmallin Pythonissa LangChain- ja CrewAI-integraatioilla, mukaan lukien julkaistut ristiinvalidoinnin testivektorit ja vaatimustenmukaisuuskartoituksen, jonka on laatinut [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tarjoaa täydentävän täsmällisen toiminnon valvontakerroksen: offline-varmennettavat hyväksyntäkuittaukset, lukittu WebAuthn- tai kvoorumivaltuutus, kertakäyttöinen kulutus suorittajan rajalla sekä eksplisiittinen määrittämättömän lopputuloksen käsittely. Sen kehysadapterit käsittelevät kuittia välttämättömänä todisteena, eivät näyttönä siitä, että ulkoinen vaikutus todella tapahtui.

Päätös oman toteutuksen ja kirjaston käytön välillä muistuttaa päätöstä oman JWT-kirjaston kirjoittamisesta tai testatun kirjaston käyttämisestä: molemmat ovat järkeviä vaihtoehtoja. Kirjasto säästää aikaa ja pienentää auditoitavaa kokonaisuutta; alusta asti itse tekeminen pakottaa ymmärtämään jokaisen primitiivin. Tässä oppitunnissa opetetaan itse toteutettava polku, jotta sinulla on perusta kummalle tahansa valinnalle.

## Tietotesti

Testaa ymmärrystäsi ennen harjoitustehtävään siirtymistä.

**1. Kuitti allekirjoitetaan agentin yksityisellä Ed25519-avaimella. Tarkastajalla on vain julkinen avain. Voiko tarkastaja varmentaa kuitin offline-tilassa?**

<details>
<summary>Vastaus</summary>

Kyllä. Kryptografinen varmennus edellyttää vain julkista avainta ja allekirjoitettuja tavuja. Tarkastajan
on silti hankittava hyväksytty julkinen avain ja lukittava se erillään kuitista.
Kun tämä luottamusmääritys on tehty, verkkoyhteyttä ei tarvita.
</details>

**2. Hyökkääjä muuttaa kuitin `policy_id` kenttää väittääkseen, että sen hallinnassa käytettiin sallivampaa käytäntöä. Allekirjoitus tehtiin alkuperäisestä hyötykuormasta. Mitä varmennuksessa tapahtuu?**

<details>
<summary>Vastaus</summary>

Varmennus epäonnistuu. Allekirjoitus laskettiin alkuperäisen hyötykuorman kanonisista tavuista. Minkä tahansa hyötykuorman kentän muuttaminen muuttaa näitä tavuja ja mitätöi allekirjoituksen. Hyökkääjä tarvitsisi yksityisen avaimen uuden kelvollisen allekirjoituksen luomiseen, mutta hänellä ei ole sitä.
</details>

**3. Miksi kuitti sisältää `tool_args_hash` ja `result_hash` raaka-argumenttien ja tuloksen sijaan?**

<details>
<summary>Vastaus</summary>

Siihen on kaksi syytä. Ensinnäkin kuitti voidaan joutua arkistoimaan tai välittämään ympäristöissä, joissa raakasisällön paljastuminen (henkilötiedot, liiketoimintatiedot) on ongelma. Tiivisteet pitävät kuitin pienenä ja sisällön yksityisenä; tarkastaja varmistaa, että tiiviste vastaa erikseen tallennettua kopiota varsinaisesta sisällöstä. Toiseksi tiivisteillä on kiinteä koko, joten tiivisteitä sisältävän kuitin koko on rajattu riippumatta syötteiden ja tulosteiden koosta.
</details>

**4. `previous_receipt_hash` kenttä linkittää kunkin kuitin edeltäjäänsä. Jos hyökkääjä poistaa huomaamatta yhden kuitin ketjun keskeltä, mitkä kuitit muuttuvat virheellisiksi?**

<details>
<summary>Vastaus</summary>

Kaikki poistetun kuitin jälkeen tulevat kuitit. Niiden `previous_receipt_hash` kentät eivät enää vastaa todellista ketjua (koska niiden viittaamaa kuittia ei enää ole tai koska ketju osoittaa nyt toiseen edeltäjään). Poiston peittämiseksi hyökkääjän olisi allekirjoitettava kaikki myöhemmät kuitit uudelleen, mikä vaatii myöntäjän yksityisen avaimen. Millä tahansa muulla avaimella tehty uudelleenallekirjoitus epäonnistuu, kun allekirjoitusta tarkistetaan myöntäjän avaimella.
</details>

**5. Kuitti läpäisee varmennuksen. Todistaako se, että agentin toiminta oli oikea, perusteltu tai käytännön mukainen?**

<details>
<summary>Vastaus</summary>

Ei. Lukitun avaimen ja ketjun kontekstissa kelvollinen kuitti todistaa allekirjoituksen alkuperän,
sisällön eheyden sekä linkin esitettyyn edeltäjään. Se EI todista, että
toiminta oli oikea tai että se suoritettiin, että käytäntö arvioitiin, että aikaleima on
luotettu tai että tietuejoukko on täydellinen. Tämä on oppitunnin tärkein rajaus.
</details>

## Harjoitustehtävä

Avaa `code_samples/18-signed-receipts.ipynb` ja suorita kaikki neljä osiota:

1. **Osio 1**: Allekirjoita ensimmäinen kuittisi ja varmista se.
2. **Osio 2**: Peukaloi kuittia ja tarkkaile, miten varmennus epäonnistuu.
3. **Osio 3**: Rakenna kolmen kuitin ketju ja varmista ketjun eheys.
4. **Osio 4**: Sovella mallia Microsoft Agent Frameworkilla rakennettuun agenttiin: kääri työkalukutsu kuitin allekirjoittavaan käsittelyyn ja varmista kuitti sitten itsenäisesti.

**Lisähaaste 1:** laajenna kuittiskeemaa itse valitsemallasi lisäkentällä (esimerkiksi jäljitykseen käytettävällä pyyntötunnuksella), päivitä kanoninen allekirjoituslogiikka sisällyttämään se ja varmista, että kuitti voidaan edelleen allekirjoittaa ja varmentaa onnistuneesti. Muuta sitten kenttää allekirjoituksen jälkeen ja varmista, että varmennus epäonnistuu. Tämä pakottaa ymmärtämään, miten jokainen kanonisen koodauksen tavu vaikuttaa allekirjoitukseen.

**Lisähaaste 2:** laske kahdesta kuitistasi SHA-256-tiiviste (liittämällä niiden kanoniset tavut yhteen deterministisessä järjestyksessä) ja lisää tuloksena saatu tiiviste kolmannen kuitin uudeksi kentäksi ennen sen allekirjoittamista. Varmista, että kaikki kolme kuittia voidaan edelleen allekirjoittaa ja varmentaa onnistuneesti. Olet juuri rakentanut yksivaiheisen sisällyttämistodisteen: kolmannen kuitin haltija voi todistaa kahden ensimmäisen olleen olemassa sen allekirjoitushetkellä paljastamatta niiden sisältöä. Tämä on valikoivan paljastamisen kuittien käyttämä malli laajassa mittakaavassa (Merkle-sitoumukset, RFC 6962).

## Yhteenveto

Kryptografiset kuitit tarjoavat tekoälyagenteille tarkastusketjun, joka on

- **itsenäisesti varmennettavissa lukittujen luottamusavainten perusteella**: hyväksytyt julkiset avaimet ja allekirjoitetut tavut hallussaan pitävä osapuoli voi varmentaa sen ilman riippuvuutta palvelusta.
- **Väärentämisen paljastava**: muokkaaminen mitätöi allekirjoituksen.
- **Siirrettävä**: kuitti on pieni JSON-tiedosto, jonka voi arkistoida, välittää ja varmentaa missä tahansa.
- **Standardien mukainen**: perustuu Ed25519:ään (RFC 8032), JCS:ään (RFC 8785)ja SHA-256:een, jotka kaikki ovat laajasti käytössä olevia primitiivejä.

Ne eivät korvaa syötteiden validointia, käytäntöjen valvontaa, suorittajan hyväksyntää,
lopputuloksen todisteita, kattavuuden valvontaa tai identiteetti-infrastruktuuria. Ne muodostavat
perustan näille kerroksille. Säännellyissä tai usean organisaation työnkuluissa kuitit mahdollistavat tiettyjen
myöntäjän lausuntojen itsenäisen tarkistamisen tarkastajan oman luottamusmäärityksen mukaisesti.

Tärkein opetus: kuitit todistavat, että tietty avain allekirjoitti tietyn
sisällön. Mukana oleva aikaleima on allekirjoittajan väite, ellei sitä ole erikseen aikaleimavarmennettu. Kuitti
ei todista, että sen sisältö oli totta, että toiminto suoritettiin tai että
tietuejoukko on täydellinen. Pidä nämä erot selvästi mielessä.

## Tuotantokäytön tarkistuslista

Kun olet valmis siirtymään tästä oppitunnista kuitilla allekirjoitettujen agenttien käyttöönottoon todellisessa ympäristössä:

- [ ] **Siirrä allekirjoitusavain pois kehittäjän kannettavalta tietokoneelta.** Käytä Azure Key Vaultia, AWS KMS:ää tai laitteistotietoturvamoduulia. Kuittien allekirjoittamiseen käytetty yksityinen avain ei saa koskaan olla lähdekoodinhallinnassa tai selväkielisenä sovelluspalvelimilla.
- [ ] **Määritä varmennusavainten luottamus.** Julkaise avaimet JWK Setin tai rekisterin kautta ja anna luottaville osapuolille mahdollisuus lukita hyväksytty myöntäjän identiteetti, avainjoukko ja kiertokäytäntö yksittäisten kuittien ulkopuolella. Pelkkä kuittiin upotettu avain ei ole luottamusankkuri.
- [ ] **Ankkuroi ketju ulkoisesti.** Kirjoita ketjun viimeisin tiiviste säännöllisesti läpinäkyvyyslokiin (kuten Sigstore Rekoriin, RFC 3161 -aikaleimapalveluun tai toiseen sisäiseen järjestelmään) jotta ulkopuolinen osapuoli voi varmistaa, että ketju oli olemassa kyseisenä ajankohtana.
- [ ] **Tallenna kuitit muuttumattomasti.** Vain lisäyksen salliva blob-tallennus (Azure Storage muuttumattomuuskäytännöillä tai AWS S3 Object Lock) estää sisäpiiriläistä muuttamasta historiaa tallennuskerroksessa.
- [ ] **Päätä säilytysajasta.** Monet vaatimustenmukaisuusjärjestelmät edellyttävät usean vuoden säilytystä. Varaudu kuittien määrän kasvuun: (kunkin kuitin koko on ~500 tavua; 10 000 kutsua päivässä tekevä agentti tuottaa ~1,8 Gt vuodessa).
- [ ] **Dokumentoi, mitä kuitit eivät kata.** Kuitit todistavat allekirjoituksen alkuperän, eheyden ja järjestyksen. Toimintaohjeessa tulee nimenomaisesti luetella, mitä muita hallintakeinoja (syötteiden validointia, käytäntöjen valvontaa, nopeusrajoituksia ja identiteetti-infrastruktuuria) käytetään kuittien rinnalla hallintamallissasi.

### Lisää kysymyksiä tekoälyagenttien suojaamisesta?

Liity [Microsoft Foundry Discordiin](https://aka.ms/ai-agents/discord) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Tämän oppitunnin lisäksi

Tässä oppitunnissa käsitellään yksittäisen kuitin allekirjoittamista ja tiivisteketjuja. Samat primitiivit yhdistyvät useiksi edistyneemmiksi malleiksi, joihin saatat törmätä hallintamallisi kehittyessä:

- **Valikoiva paljastaminen.** Kun kuitin kentät sidotaan erikseen (RFC 6962 -tyyliseen Merkle-puuhun), voit paljastaa tietyt kentät tietyille tarkastajille ja todistaa muiden pysyneen muuttumattomina paljastamatta niitä. Hyödyllistä silloin, kun saman kuitin on täytettävä sekä kattavan auditoinnin vaatimukset (joka edellyttää täydellisyyttä) että GDPR:n kaltaisten tietojen minimointia koskevien säädösten vaatimukset (joiden mukaan tarkastajan tulisi nähdä vain välttämätön).
- **Kuittien peruuttaminen.** Jos allekirjoitusavain vaarantuu, tarvitset keinon merkitä kaikki kyseisellä avaimella allekirjoitetut kuitit epäluotetuiksi tietystä ajankohdasta alkaen. Vakiomalleja ovat lyhytikäiset allekirjoitusavaimet ja julkaistu peruutusluettelo tai peruutusmerkinnät sisältävä läpinäkyvyysloki.
- **Kahdenvälinen / jaetun allekirjoituksen kuitti.** Joissakin toteutuksissa allekirjoitettu hyötykuorma jaetaan ennen suoritusta tuotettavaan (`authorization_*`) ja suorituksen jälkeen tuotettavaan (`result_*`) osaan, joilla on itsenäiset allekirjoitukset. Tämä on hyödyllistä, kun valtuutuspäätöksen ja havaitun tuloksen tuottavat eri toimijat tai ne syntyvät eri aikoina. Tämä malli voidaan lisätä tässä oppitunnissa opetetun kuittimuodon päälle.
- **Hyötykuorman koostaminen.** Kuitti sinetöi kaikki siihen lisäämäsi tavut `result_hash`. Todellisen maailman hyötykuormat ovat usein monipuolisempia kuin yhden työkalukutsun tulos: ennakkopäätöksen päättely (mallin ennuste, harkitut vaihtoehdot, todisteet ja niiden kattavuus, riskiasetelma, vastuuvelvollisuusketju, portin tulos) voivat kaikki sisältyä hyötykuormaan, jonka yksi kuitti sinetöi. Näin kuittimuoto pysyy pelkistettynä ja hyötykuormien skeemat voivat kehittyä toimialakohtaisesti.
- **Toteutusten välinen vaatimustenmukaisuus.** Saman kuittimuodon useat toisistaan riippumattomat toteutukset (Python, TypeScript, Rust, Go) voidaan ristiinvarmentaa yhteisillä testivektoreilla. Jos rakennat oman toteutuksen, sen validointi julkaistuja vektoreita vasten vahvistaa yhteensopivuuden siirtotasolla.
- **Siirtyminen kvanttiturvallisuuteen.** Ed25519 on nykyään laajasti käytössä, mutta se ei ole kvanttiturvallinen. Pelkkä `alg` merkintä ei ole siirtymä: profiilissa on määriteltävä ML-DSA-avainten koodaus, kanoniset allekirjoitettavat tavut, varmennus, luottavan osapuolen käytäntö, heikompaan menetelmään palautumisen esto ja siirtymän semantiikka. Suunnittele ja testaa kaksoisallekirjoitukseen perustuva siirtymä yhteisillä testivektoreilla ennen yhteensopivuusväitteiden esittämistä.

## Lisäresurssit

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastuullinen tekoäly Microsoft Foundryssa</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-käyrien digitaalinen allekirjoitusalgoritmi (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-kanonisointijärjestelmä (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Valikoivan paljastamisen kuiteissa käytettävä Merkle-puun rakenne)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline-varmennettavat päätöskuitit</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Toteutusten väliset vaatimustenmukaisuustestivektorit</a> tässä oppitunnissa käytetylle kuittimuodolle (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentaatio</a> (Ed25519 Pythonissa)

## Edellinen oppitunti

[Paikallisten tekoälyagenttien luominen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->