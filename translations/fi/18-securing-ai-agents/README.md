[Katso oppitunnin video: Tekoälyagenttien suojaaminen kryptografisilla kuiteilla](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Microsoftin sisältötiimi lisää oppituntivideon ja pikkukuvan yhdistämisen jälkeen oppituntien 14 ja 15 mallin mukaisesti.)_

# Tekoälyagenttien suojaaminen kryptografisilla kuiteilla

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Miksi tekoälyagenttien kirjausketjut ovat tärkeitä vaatimustenmukaisuuden, virheenkorjauksen ja luottamuksen kannalta.
- Mikä kryptografinen kuitti on ja miten se eroaa allekirjoittamattomasta lokirivistä.
- Miten luodaan allekirjoitettu kuitti agentin työkalukutsusta pelkällä Pythonilla.
- Miten kuitti varmennetaan offline-tilassa ja havaitaan peukalointi.
- Miten kuitit ketjutetaan niin, että yhden kuitin poistaminen tai järjestyksen muuttaminen katkaisee ketjun.
- Mitä kuitit todistavat ja mitä ne nimenomaisesti eivät todista.

## Oppimistavoitteet

Kun olet suorittanut tämän oppitunnin, osaat:

- Tunnistaa virhetilanteet, jotka tekevät agentin toimien kryptografisesta alkuperäketjusta tarpeellisen.
- Luoda kanonisen JSON-kuorman sisältävän Ed25519-allekirjoitetun kuitin.
- Varmentaa kuitin itsenäisesti käyttämällä vain allekirjoittajan julkista avainta.
- Havaita peukaloinnin suorittamalla varmennuksen uudelleen muokatulle kuitille.
- Luoda tiivisteketjutettujen kuittien sarjan ja selittää, miksi ketju on tärkeä.
- Tunnistaa rajan sen välillä, mitä kuitit todistavat (attribuutio, eheys, järjestys) ja mitä ne eivät todista (toiminnan oikeellisuus, käytännön asianmukaisuus).

## Ongelma: agenttisi kirjausketju

Kuvitellaan, että olet ottanut käyttöön tekoälyagentin Contoso Travelille. Agentti lukee asiakkaiden pyyntöjä, kutsuu lentoyhtiöiden sovellusrajapintaa vaihtoehtojen hakemiseksi ja varaa paikkoja asiakkaiden puolesta. Viimeisellä neljänneksellä agentti käsitteli 50 000 varausta.

Tänään saapuu tilintarkastaja. Hän esittää yksinkertaisen kysymyksen: ”Näytä, mitä agenttisi teki.”

Annat hänelle lokitiedostosi. Tilintarkastaja tutkii niitä ja esittää vaikeamman kysymyksen: ”Mistä tiedän, ettei näitä lokeja ole muokattu?”

Tämä on kirjausketjun ongelma. Useimmat agenttien käyttöönotot perustuvat nykyään seuraaviin:

- **Sovelluslokit**: agentin itsensä kirjoittamia, ja kuka tahansa tiedostojärjestelmän käyttöoikeuden omaava voi muokata niitä.
- **Pilvipalveluiden lokituspalvelut**: alustan tasolla peukaloinnin paljastavia, mutta vain jos tilintarkastaja luottaa alustan ylläpitäjään.
- **Tietokantojen tapahtumalokit**: sopivat hyvin tietokantamuutoksiin, mutta eivät mielivaltaisiin työkalukutsuihin.

Mikään näistä ei pysty vastaamaan tilintarkastajan kysymykseen ilman, että tilintarkastajan on luotettava johonkuhun (sinä, pilvipalveluntarjoajasi, tietokantatoimittajasi). Sisäisessä käytössä tällainen luottamus on usein hyväksyttävää. Säännellyissä käyttökohteissa (rahoitus, terveydenhuolto, mikä tahansa EU:n tekoälysäädöksen piiriin kuuluva) se ei ole.

Kryptografiset kuitit rajaavat tätä ongelmaa tekemällä allekirjoitetusta lausumasta itsenäisesti
varmennettavan. Tilintarkastaja tarvitsee silti erillisen, kuitin ulkopuolisen syyn luottaa allekirjoitusavaimeen ja
lausuman tuottaneeseen komponenttiin. Sisällytetty avain todistaa sisäisen johdonmukaisuuden,
ei myöntäjän henkilöllisyyttä tai valvonnan sijoittumista.

## Mikä on kryptografinen kuitti?

Kuitti on JSON-objekti, joka tallentaa tiedot agentin toiminnasta ja on allekirjoitettu digitaalisella allekirjoituksella.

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

Kolme ominaisuutta tekevät varsinaisen työn:

1. **Allekirjoitus**. Agentin yhdyskäytävä allekirjoittaa kuitin Ed25519-yksityisavaimella. Kuka tahansa vastaavan julkisen avaimen haltija voi varmentaa allekirjoituksen offline-tilassa. Luottavan osapuolen on kiinnitettävä kyseinen avain tai haettava se kuitin ulkopuolisesta luotetusta rekisteristä. Minkä tahansa allekirjoitetun kentän peukalointi mitätöi allekirjoituksen.

2. **Kanoninen koodaus**. Ennen allekirjoittamista kuitti sarjoitetaan JSON Canonicalization Scheme -menetelmän (JCS, RFC 8785) mukaisesti. Näin varmistetaan, että kaksi samaa loogista kuittia tuottavaa toteutusta tuottavat tavutasolla identtisen tulosteen. Ilman kanonisointia eri JSON-sarjoittimet tuottaisivat samalle sisällölle eri allekirjoitukset.

3. **Tiivisteketjutus**. `previous_receipt_hash`-kenttä linkittää kunkin kuitin sitä edeltävään kuittiin. Kuitin poistaminen tai järjestyksen muuttaminen katkaisee esitetyn sarjan. Katkaisun tai allekirjoittajan hallitseman uudelleenkirjoituksen havaitseminen edellyttää myös kiinnitettyä nykyistä ketjun päätä, riippumattomasti todennettua tarkistuspistettä tai todennettua suljetun joukon sitoumusta.

Yhdessä nämä ominaisuudet tarjoavat kolme takuuta:

- **Attribuutio avaimeen**: tämä avain allekirjoitti tämän sisällön. Organisaation tai henkilön tunnistaminen edellyttää luotettua avainsidosta.
- **Eheys**: sisältöä ei ole muutettu allekirjoittamisen jälkeen.
- **Järjestys varmennetussa sarjassa**: tämä kuitti linkittyy kyseiseen edeltäjään.

## Kuitin luominen Pythonilla

Kuitin luomiseen ei tarvita erityistä kirjastoa. Kryptografiset primitiivit ovat laajalti saatavilla, ja logiikka vie vain muutaman kymmenen riviä Python-koodia.

`code_samples/18-signed-receipts.ipynb`-harjoituksissa käydään läpi koko työnkulku. Lähdekoodin hallinnassa oleva `code_samples/18-signed-receipts.execution-receipt.json` tallentaa viimeisimmän puhtaan suorituksen tarkan muistikirjan tiivisteen, Python-ympäristön, solumäärän ja tarkistukset muuttamatta oppitunnin tallennettuja tuloksia. Yhteenvetoversio:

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

Siinä on koko allekirjoitusprosessi. Muistikirjan harjoituksissa käydään läpi kaikki vaiheet.

## Kuitin varmentaminen ja peukaloinnin havaitseminen

Varmentaminen on käänteinen toimenpide:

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

Tämä funktio ottaa syötteeksi kuitin ja myöntäjän julkisen avaimen ja palauttaa `True`, jos allekirjoitus on kelvollinen, ja muussa tapauksessa `False`; näin toimitaan myös silloin, kun syöte on virheellistä. Verkkokutsua tai varmennuspalvelua ei tarvita: kun sinulla on myöntäjän avain, varmennus tapahtuu kokonaan paikallisesti ja offline-tilassa. Tarvitset kuitenkin kyseisen avaimen, joka on hankittava muualta kuin itse kuitista.

Muistikirjassa peukaloinnin havaitseminen käydään läpi seuraavasti:

1. Luodaan kelvollinen kuitti ja varmistetaan, että se voidaan varmentaa.
2. Muokataan yhtä `tool_args_hash`-kentän tavua.
3. Suoritetaan varmennus uudelleen ja havaitaan sen epäonnistuminen.
4. Muokataan kuittia uudelleen, mutta allekirjoitetaan se tällä kertaa hyökkääjän luomalla avaimella ja upotetaan kyseinen avain kuittiin.

Vaiheeseen 4 kannattaa pysähtyä. Kuitti on sisäisesti johdonmukainen: sen allekirjoitus on aito sen sisällölle ja sen sisältämälle avaimelle, joten se voidaan varmentaa kuitissa olevan avaimen avulla. Se epäonnistuu vain silloin, kun sitä verrataan myöntäjän oikeaan avaimeen. Vaiheissa 2 ja 3 havaitaan hyökkääjä, joka ei vaivautunut allekirjoittamaan kuittia uudelleen; vaiheessa 4 havaitaan se, joka sen teki.

Tämä on käytännön osoitus siitä, että kuitit paljastavat peukaloinnin: mikä tahansa allekirjoitetun kentän muutos rikkoo allekirjoituksen, kunhan varmennuksessa käytetään avainta, jota hyökkääjä ei ole toimittanut. `signature`-objekti itsessään on allekirjoitettujen tavujen ulkopuolella, minkä vuoksi varmennukseen käytettävän avaimen on oltava peräisin muualta kuin kuitista.

## Kuittien ketjuttaminen monivaiheisille agenteille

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

Kunkin kuitin mukana tallennetaan sitä edeltävän kuitin tiiviste. Jotta hyökkääjä voisi poistaa kuitin 2 huomaamatta, hänen pitäisi joko:

- Muokata kuitin 3 `previous_receipt_hash`-kenttää (mikä rikkoo kuitin 3 allekirjoituksen), TAI
- väärentää uuden allekirjoituksen muokatulle kuitille 3 (mikä edellyttää agentin yksityisavainta).

Jos yksityisavain on laitteistopohjaisessa avainsäilössä ja varmentajat tarkistavat jokaisen kuitin myöntäjän julkista avainta vasten, joka on hankittu riippumattomasti (julkaistusta JWK-joukosta tai kiinnitetyistä määritysarvoista), kumpikaan hyökkäys ei onnistu huomaamatta. Avaimen julkaiseminen jokaisen kuitin sisällä ei riitä: hyökkääjä voi allekirjoittaa kuitin uudelleen omalla avaimellaan ja upottaa sen tilalle; tätä kuvaa testitapaus `04_resigned_receipt.json`.

Muistikirjassa käydään läpi seuraavat vaiheet:

1. Luodaan kolmen kuitin ketju.
2. Varmistetaan, että kunkin kuitin `previous_receipt_hash` vastaa sitä edeltävän kuitin todellista tiivistettä.
3. Peukaloidaan yhtä keskellä ketjua olevaa kuittia ja havaitaan, että ketju katkeaa juuri kyseisestä kohdasta.

Näin luot kirjausketjun, jonka ulkopuolinen tilintarkastaja voi varmentaa omia
kiinnitettyjä myöntäjäavaimiaan ja ketjun tarkistuspisteitä käyttäen luottamatta muokattavissa olevaan lokivarastoosi.

## Mitä kuitit todistavat (ja mitä ne eivät todista)

Tämä on oppitunnin tärkein osio. Kuitit ovat tehokkaita, mutta niiden tarjoamat takuut ovat rajallisia.

**Kuitit todistavat kolme asiaa:**

1. **Attribuutio**: tietty avain allekirjoitti tietyn kuorman.
2. **Eheys**: kuormaa ei ole muutettu allekirjoittamisen jälkeen.
3. **Järjestys esitetyssä ja varmennetussa sarjassa**: tämä kuitti linkittyy kyseiseen edeltäjään.

**Kuitit EIVÄT todista seuraavia:**

1. **Oikeellisuus**: että agentin toiminta oli oikea. Väärästä vastauksesta voidaan allekirjoittaa kuitti aivan yhtä siististi kuin oikeasta vastauksesta.
2. **Käytäntöjen noudattaminen**: että kohteessa `policy_id` mainittu käytäntö todella arvioitiin tai että se olisi sallinut tämän toiminnon, jos sitä olisi tarkistettu. Kuitti tallentaa sen, mitä väitettiin, ei sitä, mitä valvottiin.
3. **Avaimen ylittävä henkilöllisyys**: kuitissa sanotaan ”tämä avain allekirjoitti tämän sisällön”. Siinä ei sanota ”tämä ihminen hyväksyi tämän”. Avaimen yhdistäminen henkilöön tai organisaatioon edellyttää erillistä identiteetti-infrastruktuuria (hakemistoa, julkisten avainten rekisteriä jne.).
4. **Syötteiden todenperäisyys**: jos agentti saa manipuloidun kehotteen ja toimii sen perusteella, kuitti tallentaa toiminnan uskollisesti. Kuitit tulevat syötteiden validoinnin jälkeen; ne eivät korvaa sitä.
5. **Suorittaminen tai vaikutus todelliseen maailmaan**: kutsun jälkeinen kuitti tallentaa sen, mitä sen myöntäjä väittää tapahtuneen. Suorituksen tai ulkoisen vaikutuksen todentaminen edellyttää näyttöä todellisesta suorittajasta tai palveluntarjoajan rajapinnasta.
6. **Kattavuus**: kuitin puuttuminen voi tarkoittaa, että toiminto estettiin, jätettiin pois, katosi tai jäi instrumentoinnin ulkopuolelle. Puuttumisesta tulee näyttöä vain todennetussa suljetussa joukossa.
7. **Luotettu aika**: allekirjoitettu aikaleima todistaa, että allekirjoittaja sisällytti kyseisen arvon; se ei todista, että arvo oli oikea. Luotettu aika edellyttää erillistä aikaviranomaista tai todennettua tarkistuspistettä.

**Kuitissa oleva avain ei ole se avain, jolla varmennat.** Tämä seuraa kohdasta 3, ja tässä kohtaa eron on muutettava koodiasi eikä vain ymmärrystäsi. Yllä olevan esimerkin `public_key` on mukana, jotta esimerkki olisi itsenäinen. Varmentaja ei saa koskaan luottaa siihen. Kuka tahansa voi ottaa kuitin, muuttaa sitä, allekirjoittaa sen luomallaan avaimella ja upottaa kyseisen avaimen kuittiin; näin syntyvä kuitti voidaan varmentaa täydellisesti itseään vasten. Tämä on testitapaus `04_resigned_receipt.json` kohteessa `sample_receipts/`, ja siksi yllä oleva `verify_receipt` ottaa avaimen argumenttina sen sijaan, että lukisi sen kuitista. Hanki myöntäjän avain riippumattomasti alla olevasta Tuotannon tarkistuslistasta löytyvästä JWK-joukosta tai muusta etukäteen kiinnittämästäsi luottamuksen ankkurista ja varmennus sen avulla. Allekirjoitus, joka tarkistetaan saman kirjekuoren mukana saadulla avaimella, todistaa vain, että kirjekuori on sisäisesti johdonmukainen.

Tällä rajauksella on merkitystä kahdesta syystä:

- Se kertoo, mihin kuitteja voi käyttää: agentin toiminnan tekemiseen auditoitavaksi ja peukaloinnin paljastavaksi myös organisaatiorajojen yli.
- Se kertoo, mitä lisäkerroksia edelleen tarvitaan: syötteiden validointi (oppitunti 6), käytäntöjen valvonta (käsitellään lyhyesti alla) ja identiteetti-infrastruktuuri (ei kuulu tämän oppitunnin aihepiiriin).

Yleinen virhe on olettaa, että ”meillä on kuitit” tarkoittaa ”meitä ohjataan”. Näin ei ole. Kuitit ovat perusta. Hallinto on järjestelmä, jonka rakennat sen päälle.

## Hyväksyjän allekirjoituksen sitominen täsmälliseen toimintoon

Yllä oleva kohta 3 ansaitsee oman osionsa: toimintakuitti sanoo ”tämä avain allekirjoitti tämän sisällön”, ei koskaan ”ihminen hyväksyi tämän”. Suuren riskin toimissa (hyvitykset, poistot, tilisiirrot) erillinen hyväksyjän allekirjoitus voi sitoa hyväksynnän täsmälliseen toimintoon. Avaimen yhdistäminen ihmiseen ja ihmisen läsnäolon tarkistaminen ovat edelleen erillisiä vastuita.

Jatkomuistikirjassa `code_samples/human-authorization-receipts.ipynb` lisätään toinen kuittityyppi, `human.approval.v1`, joka käyttää samaa kirjekuorirakennetta kuin oppitunnin kuitit (tyypitetty kuorma, jonka Ed25519 allekirjoittaa sen kanonisten JCS-tavujen perusteella; `signature`-objekti jää allekirjoitettujen tavujen ulkopuolelle). Hyväksyjän avain allekirjoittaa **koko kanonisen toiminnon ja sen tiivisteen**; agentin avain allekirjoittaa väitteen, joka sisältää **saman toimintotiivisteen** sekä `parent_approval_ref`-arvon, joka on hyväksynnän `receipt_hash`, samalla tavalla kuin yllä rakentamassasi ketjussa `previous_receipt_hash`. Yksi `verify_chain` käy molemmat aineistot läpi käyttäen **erillisiä kiinnitettyjä avainrekistereitä** (hyväksyjän avaimet ja agentin avaimet), joten koodipolku on yhteinen, mutta valtuudet eivät koskaan ole.

Tämän huolellisesti muotoiltu hyöty: *kiinnitetty hyväksyjän avain allekirjoitti täsmälleen tämän
toiminnon, ja agentin avain allekirjoitti myöhemmin lausuman, joka sisälsi saman toimintotiivisteen.*
Tämä on hyödyllistä näyttöä, mutta se ei yksin todista, että toiminto suoritettiin. Suorituksen
valvomiseksi täsmälleen sama hyväksyntä on myös varattava ja käytettävä kerran
varsinaisen suorittajan rajapinnassa; palveluntarjoajan epäselviksi jäävät tulokset on jätettävä epäselviksi eikä niitä saa
yrittää uudelleen sokeasti. Muistikirjan kieltäytymistestit tarkistavat kuittiketjun kerroksen:

- peukalointi, hämmentynyt sijainen, väärennetyt avaimet ketjun kummallakin puolella ja virheellinen syöte;
- **vanhentunut valtuutus**: allekirjoitus, joka voidaan yhä varmentaa mutta joka hylätään, koska käytäntöversio on muuttunut, hyväksyjän avain on poistettu kiinnitetystä rekisteristä tai hyväksyntä vanheni ennen annettua varmennusaikaa;
- **tiivisteen korvaaminen**: kelvollisesti allekirjoitettu toimintakuitti viittaa *todelliseen* hyväksyntään, joka sitoo *eri kanonisen toiminnon*.

Jokaisen virheen yhteydessä toiminto hylätään eri syystä, joten hylkäystä lukeva tilintarkastaja voi erottaa toisistaan vanhentuneen valtuutuksen ja muuttuneen väitetyn toiminnon. Varmennus on vain luku -toiminto ja toistettavissa: se ei kuluta hyväksyntää eikä kutsu palveluntarjoajaa. Erillinen suorittaja tarvitsee pysyvän, atomisen uudelleentoiston eston sekä nimenomaiset onnistumis-, epäonnistumis- ja epäselvät lopputulokset. Ihmisen hyväksyntää koskeva kuitti on tämän oppitunnin määrittelemä opetuksellinen kokonaisuus, ei kohteessa `draft-farley-acta-signed-receipts` määritelty kuittityyppi.

## Tuotantokäyttöä koskevat viitteet

Tämän oppitunnin Python-koodi on tarkoituksella hyvin pelkistetty, jotta voit lukea jokaisen rivin ja ymmärtää tarkasti, mitä tapahtuu. Tuotantokäytössä sinulla on kaksi vaihtoehtoa:

1. **Rakenna suoraan kryptografisten primitiivien varaan.** Yllä näkemäsi 50 riviä riittävät moniin käyttötapauksiin. PyNaCl (Ed25519) ja `jcs`-paketti (kanoninen JSON) ovat hyvin ylläpidettyjä ja auditoituja kirjastoja.

2. **Käytä tuotantokäyttöön tarkoitettua kuittikirjastoa.** Useat avoimen lähdekoodin projektit toteuttavat saman mallin lisäominaisuuksilla (avainten kierto, erävarmennus, JWK Set -jakelu ja integraatio käytäntömoottoreihin):
   - Allekirjoitusputki käyttää riippumattoman IETF:n Internet-luonnoksen JCS- ja allekirjoituksen soveltamisalan käytäntöjä ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), versio 02). Tämän oppitunnin litteä opetuskäyttöön tarkoitettu kuitti eroaa luonnoksen `{payload, signature}`-kuoresta, eikä sitä esitetä luonnoksen mukaisena toteutuksena. Luonnoksessa julkaistaan yhteinen vaatimustenmukaisuustestisarja ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) toteutuksille, jotka käyttävät sen siirtomuotoa.
   - Microsoft Agent Governance Toolkit yhdistää kuitit Cedar-pohjaisiin käytäntöpäätöksiin. Katso kyseisen repositorion opetusohjelmasta 33 päästä päähän ulottuva esimerkki.
   - `protect-mcp` (npm)- ja `@veritasacta/verify` (npm)-paketit tarjoavat Node-pohjaisen toteutuksen kuittien allekirjoittamiseen ja offline-varmennukseen. Ne on tarkoitettu minkä tahansa MCP-palvelimen käärimiseen väärentämisen paljastavaan tarkastusketjuun, mukaan lukien yhteisallekirjoitusta odottava työnkulku, jossa keskeytetty toiminto tuottaa toiminnon tiivisteeseen sidotun hyväksyntäkuittauksen (työpöytätyönkulussa WebAuthn-tuettu). Tämä on sama hyväksyntäkuittausmalli kuin yllä olevassa ihmisen hyväksyntää käsittelevässä muistikirjassa.
   - Python-SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) tarjoaa saman Ed25519 + JCS -allekirjoitusmallin Pythonissa LangChain- ja CrewAI-integraatioilla, mukaan lukien julkaistut ristiinvalidoinnin testivektorit ja [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210):n kautta lisätyn vaatimustenmukaisuuskartoituksen.
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tarjoaa täydentävän tarkan toiminnon valvontakerroksen: offline-varmennettavat hyväksyntäkuittaukset, kiinnitetyn WebAuthn- tai quorum-valtuutuksen, kertakäyttöisen kulutuksen suorittajan rajalla ja eksplisiittisen määrittämättömän lopputuloksen polun. Sen kehysadapterit käsittelevät kuittausta välttämättömänä näyttönä eivätkä todisteena siitä, että ulkoinen vaikutus tapahtui.

Päätös oman ratkaisun tekemisen ja kirjaston käytön välillä muistuttaa päätöstä oman JWT-kirjaston kirjoittamisen ja testatun kirjaston käytön välillä: kumpikin on järkevä vaihtoehto; kirjasto säästää aikaa ja pienentää auditoitavaa pinta-alaa; alusta asti itse tekeminen pakottaa ymmärtämään jokaisen primitiivin. Tässä oppitunnissa opetetaan alusta asti itse tekemisen polku, jotta sinulla on pohja kumpaankin vaihtoehtoon.

## Tietotesti

Testaa ymmärryksesi ennen harjoitustehtävään siirtymistä.

**1. Kuitti allekirjoitetaan agentin yksityisellä Ed25519-avaimella. Auditoijalla on vain julkinen avain. Voiko auditoija varmentaa kuitin offline-tilassa?**

<details>
<summary>Vastaus</summary>

Kyllä. Kryptografinen varmennus vaatii vain julkisen avaimen ja allekirjoitetut tavut.
Auditoijan on silti hankittava ja kiinnitettävä hyväksytty julkinen avain kuitista riippumatta.
Luottamusmäärityksen tekemisen jälkeen verkkokutsua ei tarvita.
</details>

**2. Hyökkääjä muokkaa kuitin kenttää `policy_id` väittääkseen, että sitä hallitsi sallivampi käytäntö. Allekirjoitus tehtiin alkuperäisestä hyötykuormasta. Mitä varmennuksen aikana tapahtuu?**

<details>
<summary>Vastaus</summary>

Varmennus epäonnistuu. Allekirjoitus laskettiin alkuperäisen hyötykuorman kanonisista tavuista. Minkä tahansa hyötykuorman kentän muokkaaminen muuttaa näitä tavuja, jolloin allekirjoitus muuttuu virheelliseksi. Hyökkääjä tarvitsisi yksityisen avaimen uuden kelvollisen allekirjoituksen luomiseen, eikä hänellä ole sitä.
</details>

**3. Miksi kuitti sisältää kentät `tool_args_hash` ja `result_hash` raakamuotoisten argumenttien ja tuloksen sijaan?**

<details>
<summary>Vastaus</summary>

Siihen on kaksi syytä. Ensinnäkin kuitti voidaan joutua arkistoimaan tai välittämään ympäristöissä, joissa raakatietojen (henkilötiedot, liiketoimintatiedot) paljastuminen on ongelma. Hajautus pitää kuitin pienenä ja sisällön yksityisenä; auditoija varmistaa, että tiiviste vastaa erikseen tallennettua kopiota varsinaisesta sisällöstä. Toiseksi tiivisteillä on kiinteä koko, joten tiivisteitä sisältävän kuitin koko on rajattu riippumatta syötteiden ja tulosteiden koosta.
</details>

**4. Kenttä `previous_receipt_hash` yhdistää kunkin kuitin edeltäjäänsä. Jos hyökkääjä poistaa salaa yhden kuitin ketjun keskeltä, mikä muuttuu virheelliseksi?**

<details>
<summary>Vastaus</summary>

Kaikki poistetun kuitin jälkeiset kuitit. Niiden `previous_receipt_hash`-kentät eivät enää vastaa todellista ketjua (koska niiden viittaamaa kuittia ei enää ole tai ketju osoittaa nyt eri edeltäjään). Piilottaakseen poiston hyökkääjän pitäisi allekirjoittaa kaikki myöhemmät kuitit uudelleen, mikä vaatii myöntäjän yksityisen avaimen. Millä tahansa muulla avaimella tehty uudelleenallekirjoitus epäonnistuu, kun sitä verrataan myöntäjän avaimeen.
</details>

**5. Kuitin varmennus onnistuu. Todistaako se, että agentin toiminto oli oikea, perusteltu tai käytännön mukainen?**

<details>
<summary>Vastaus</summary>

Ei. Kiinnitetyn avaimen ja ketjukontekstin puitteissa kelvollinen kuitti todistaa allekirjoituksen liitettävyyden allekirjoittajaan,
sisällön eheyden ja linkin esitettyyn edeltäjään. Se EI todista, että
toiminto oli oikea tai suoritettiin, että käytäntö arvioitiin, että aikaleima on
luotettu tai että tietuejoukko on täydellinen. Tämä on oppitunnin tärkein rajaus.
</details>

## Harjoitustehtävä

Avaa `code_samples/18-signed-receipts.ipynb` ja suorita kaikki neljä osiota:

1. **Osio 1**: Allekirjoita ensimmäinen kuittisi ja varmista se.
2. **Osio 2**: Peukaloi kuittia ja seuraa, kuinka varmennus epäonnistuu.
3. **Osio 3**: Rakenna kolmen kuitin ketju ja varmista ketjun eheys.
4. **Osio 4**: Sovella mallia Microsoft Agent Frameworkilla rakennettuun agenttiin: kääri työkalukutsu kuittien allekirjoittamiseen ja varmista sitten kuitti itsenäisesti.

**Lisähaaste 1:** laajenna kuittiskeemaa itse valitsemallasi lisäkentällä (esimerkiksi pyyntötunnuksella jäljitystä varten), päivitä kanoninen allekirjoituslogiikka sisällyttämään se ja varmista, että kuitin edestakainen käsittely varmennuksessa toimii edelleen. Muokkaa sitten kenttää allekirjoittamisen jälkeen ja varmista, että varmennus epäonnistuu. Tämä pakottaa sinut ymmärtämään, miten jokainen kanonisen koodauksen tavu vaikuttaa allekirjoitukseen.

**Lisähaaste 2:** laske kahden kuittisi SHA-256-tiiviste (liitä niiden kanoniset tavut yhteen määrätyssä järjestyksessä) ja sisällytä tuloksena saatu tiiviste uutena kenttänä kolmanteen kuittiin ennen sen allekirjoittamista. Varmista, että kaikkien kolmen kuitin edestakainen käsittely toimii edelleen. Olet juuri rakentanut yksivaiheisen sisällyttämistodisteen: kolmannen kuitin haltija voi todistaa, että kaksi ensimmäistä olivat olemassa sen allekirjoitushetkellä, paljastamatta niiden sisältöä. Tätä mallia valikoivan paljastamisen kuitit käyttävät laajassa mittakaavassa (Merkle-sitoumukset, RFC 6962).

## Yhteenveto

Kryptografiset kuitit tarjoavat tekoälyagenteille tarkastusketjun, joka on:

- **Itsenäisesti varmennettavissa kiinnitetyn luottamuksen puitteissa**: osapuoli, jolla on hyväksytyt julkiset avaimet ja allekirjoitetut tavut, voi varmentaa kuitin ilman riippuvuutta palvelusta.
- **Väärentämisen paljastava**: mikä tahansa muutos mitätöi allekirjoituksen.
- **Siirrettävä**: kuitti on pieni JSON-tiedosto, jonka voi arkistoida, välittää ja varmentaa missä tahansa.
- **Standardien mukainen**: perustuu Ed25519:ään (RFC 8032), JCS:ään (RFC 8785) ja SHA-256:een, jotka kaikki ovat laajasti käytössä olevia primitiivejä.

Ne eivät korvaa syötteiden validointia, käytäntöjen valvontaa, suorittajan pääsynhallintaa,
lopputuloksen näyttöä, kattavuuden valvontaa tai identiteetti-infrastruktuuria. Ne ovat perusta
näille kerroksille. Säännellyissä tai usean organisaation työnkuluissa kuitit tekevät yksittäisistä
myöntäjän lausumista itsenäisesti tarkistettavia auditoijan oman luottamusmäärityksen puitteissa.

Tärkein opetus: kuitit todistavat, että tietty avain allekirjoitti tietyn
sisällön. Mukana oleva aikaleima on allekirjoittajan väite, ellei sitä ole erikseen aikaleimattu. Kuitti
ei todista, että sen sisältö oli totta, että toiminto suoritettiin tai että
tietuejoukko on täydellinen. Pidä nämä erot tarkasti mielessä.

## Tuotantokäytön tarkistuslista

Kun olet valmis siirtymään tästä oppitunnista kuittiallekirjoitettuja agentteja koskevaan käyttöönottoon todellisessa ympäristössä:

- [ ] **Siirrä allekirjoitusavain pois kehittäjän kannettavalta tietokoneelta.** Käytä Azure Key Vaultia, AWS KMS:ää tai laitteistopohjaista tietoturvamoduulia. Kuittisi allekirjoittava yksityinen avain ei saa koskaan olla lähdekoodin hallintajärjestelmässä tai salaamattomana sovelluskoneissa.
- [ ] **Määritä luottamus varmentajan avaimiin.** Julkaise avaimet JWK Setin tai rekisterin kautta ja määritä sitten osapuolille, jotka luottavat myöntäjään, hyväksytyn myöntäjän identiteetti, avainjoukko ja kiertokäytäntö yksittäisten kuittien ulkopuolella. Pelkkä kuitin sisäinen avain ei ole luottamusankkuri.
- [ ] **Ankkuroi ketju ulkoisesti.** Kirjoita ketjun uusimman pään tiiviste säännöllisesti läpinäkyvyyslokiin (Sigstore Rekor, RFC 3161 -aikaleimapalvelu tai toinen sisäinen järjestelmä), jotta ulkopuolinen osapuoli voi vahvistaa: ”tämä ketju oli olemassa tähän aikaan”.
- [ ] **Tallenna kuitit muuttumattomasti.** Vain lisäyksen salliva blob-tallennus (Azure Storage muuttumattomuuskäytännöillä tai AWS S3 Object Lock) estää sisäpiiriläistä kirjoittamasta historiaa uudelleen tallennuskerroksessa.
- [ ] **Päätä säilytysajasta.** Monet vaatimustenmukaisuusjärjestelmät edellyttävät usean vuoden säilytystä. Suunnittele kuittien määrän kasvua varten (kukin kuitti on noin 500 tavua; 10 000 kutsua päivässä tekevä agentti tuottaa noin 1,8 Gt vuodessa).
- [ ] **Dokumentoi, mitä kuitit eivät kata.** Kuitit todistavat allekirjoittajan, eheyden ja järjestyksen. Toimintaohjeessasi tulee nimenomaisesti luetella, mitkä lisäkontrollit (syötteiden validointi, käytäntöjen valvonta, nopeusrajoitus, identiteetti-infrastruktuuri) täydentävät kuitteja hallintamallissasi.

### Onko sinulla lisää kysymyksiä tekoälyagenttien suojaamisesta?

Liity [Microsoft Foundry Discordiin](https://aka.ms/ai-agents/discord), tapaa muita oppijoita, osallistu vastaanottoajoille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Oppitunnin jatkoksi

Tässä oppitunnissa käsitellään yksittäisten kuittien allekirjoittamista ja tiivisteketjutettuja sarjoja. Samoista primitiiveistä voi koostaa useita edistyneempiä malleja, joihin saatat törmätä hallintamallisi kehittyessä:

- **Valikoiva paljastaminen.** Kun kuitin kentät sitoutetaan itsenäisesti (RFC 6962 -tyylisellä Merkle-puulla), voit paljastaa tiettyjä kenttiä tietyille auditoijille ja todistaa muiden pysyneen muuttumattomina niitä paljastamatta. Hyödyllistä silloin, kun saman kuitin on täytettävä sekä kattavan auditoinnin vaatimukset (jossa halutaan täydellisyyttä) että GDPR:n kaltaiset tietojen minimointia koskevat määräykset (joiden mukaan auditoijalle näytetään vain tarpeelliset tiedot).
- **Kuittien mitätöinti.** Jos allekirjoitusavain vaarantuu, tarvitset tavan merkitä kaikki kyseisellä avaimella allekirjoitetut kuitit epäluotettaviksi tietystä ajankohdasta alkaen. Tavallisia malleja ovat lyhytikäiset allekirjoitusavaimet ja julkaistu mitätöintiluettelo tai mitätöintimerkintöjä sisältävä läpinäkyvyysloki.
- **Kahdenväliset / jaetun allekirjoituksen kuitit.** Joissakin toteutuksissa allekirjoitettu hyötykuorma jaetaan suoritusta edeltävään (`authorization_*`) ja suorituksen jälkeiseen (`result_*`) osaan, joilla on erilliset allekirjoitukset. Tämä on hyödyllistä, kun valtuutuspäätöksen ja havaitun tuloksen tuottavat eri toimijat tai ne syntyvät eri aikoina. Tätä mallia voi lisätä tässä oppitunnissa opetetun kuittimuodon päälle.
- **Hyötykuorman koostaminen.** Kuitti sinetöi ne tavut, jotka asetat kenttään `result_hash`. Todellisen maailman hyötykuormat ovat usein yksittäisen työkalukutsun tulosta monipuolisempia: ennen päätöstä syntynyt päättely (mallin ennuste, harkitut vaihtoehdot, todisteet ja niiden kattavuus, riskinäkymä, vastuuvelvollisuusketju, portin tulos) voi olla kokonaan hyötykuorman sisällä ja yhden kuitin sinetöimä. Näin kuittimuoto pysyy pelkistettynä, samalla kun hyötykuormien skeemat voivat kehittyä toimialakohtaisesti.
- **Toteutusten välinen vaatimustenmukaisuus.** Saman kuittimuodon useat riippumattomat toteutukset (Python, TypeScript, Rust, Go) tarkistavat toistensa tulokset yhteisillä testivektoreilla. Jos rakennat oman toteutuksesi, sen validointi julkaistuja vektoreita vasten vahvistaa yhteensopivuuden siirtomuodon kanssa.
- **Siirtyminen postkvanttiseen kryptografiaan.** Ed25519 on nykyään laajasti käytössä, mutta se ei kestä kvanttihyökkäyksiä. Pelkkä `alg`-merkintä ei ole siirtymä: profiilin on määriteltävä ML-DSA-avaimen koodaus, kanoniset allekirjoitetut tavut, varmennus, luottavan osapuolen käytäntö, alennushyökkäyksiltä suojautuminen ja siirtymän semantiikka. Suunnittele ja testaa kaksoisallekirjoitukseen perustuva siirtymä yhteisiä vektoreita vasten ennen yhteensopivuusväitteiden esittämistä.

## Lisäresurssit

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF:n Internet-luonnos: Allekirjoitetut päätöskuitit koneiden väliseen pääsynhallintaan</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastuullinen tekoäly Microsoft Foundryssa</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-käyrän digitaalinen allekirjoitusalgoritmi (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSONin kanonisointijärjestelmä (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Varmenteiden läpinäkyvyys</a> (valikoivan paljastamisen kuittien käyttämä Merkle-puun muodostus)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, opetusohjelma 33: Offline-tilassa varmennettavat päätöskuitit</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Toteutusten väliset vaatimustenmukaisuuden testivektorit</a> tässä oppitunnissa käytetylle kuittimuodolle (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentaatio</a> (Ed25519 Pythonissa)

## Edellinen oppitunti

[Paikallisten tekoälyagenttien luominen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->