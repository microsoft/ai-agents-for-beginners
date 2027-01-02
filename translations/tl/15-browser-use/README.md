# Pagbuo ng mga Agent para sa Paggamit ng Computer (CUA)

Nakikipag-ugnayan ang mga agent para sa paggamit ng computer sa mga website sa paraang katulad ng isang tao: nagbubukas ng browser, sinusuri ang pahina, at isinasagawa ang pinakamainam na susunod na pagkilos batay sa nakikita nila. Sa araling ito, bubuo ka ng isang agent para sa pag-automate ng browser na maghahanap sa Airbnb, kukuha ng nakaayos na datos ng mga listing, at tutukoy sa pinakamurang matutuluyan sa Stockholm.

Pinagsasama sa araling ito ang Browser-Use para sa nabigasyong pinapatakbo ng AI, ang Playwright at Chrome DevTools Protocol (CDP) para sa pagkontrol sa browser, ang Azure OpenAI para sa pangangatwirang gumagamit ng paningin, at ang Pydantic para sa nakaayos na pagkuha ng datos.

## Panimula

Saklaw ng araling ito ang:

- Pag-unawa kung kailan mas angkop ang mga agent para sa paggamit ng computer kaysa sa pag-automate gamit lamang ang API
- Pagsasama ng Browser-Use sa Playwright at CDP para sa maaasahang pamamahala sa lifecycle ng browser
- Paggamit ng vision ng Azure OpenAI at nakaayos na output ng Pydantic upang kumuha ng datos ng listing mula sa mga dynamic na web page
- Pagpapasya kung gagamit ng workflow sa pag-automate ng browser na inuuna ang agent, inuuna ang actor, o hybrid

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- I-configure ang Browser-Use gamit ang Azure OpenAI at Playwright
- Bumuo ng workflow sa pag-automate ng browser na nagna-navigate sa isang totoong website at humahawak sa mga dynamic na elemento ng UI
- Kumuha ng mga naka-type na resulta mula sa nakikitang nilalaman ng pahina at gamitin ang mga ito sa susunod na lohika ng negosyo
- Pumili sa pagitan ng mga pattern ng agent at actor batay sa kung gaano kaprediktibo ang gawain sa browser

## Halimbawa ng Code

May kasamang isang notebook tutorial ang araling ito:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Naglulunsad ng Chrome session sa pamamagitan ng CDP, naghahanap ng mga listing sa Stockholm sa Airbnb, kumukuha ng mga presyo gamit ang vision ng Browser-Use, at ibinabalik ang pinakamurang opsyon bilang nakaayos na datos.

## Mga Kinakailangan

- Python 3.12+
- May naka-configure na Azure OpenAI deployment sa iyong kapaligiran
- Naka-install sa lokal na computer ang Chrome o Chromium
- Naka-install ang mga dependency ng Playwright
- Pangunahing kaalaman sa async Python

## Pagse-set Up

I-install ang mga package na ginagamit sa notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Itakda ang mga environment variable ng Azure OpenAI na ginagamit ng notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Pangkalahatang-ideya ng Arkitektura

Ipinapakita ng notebook ang isang hybrid na workflow sa pag-automate ng browser:

1. Nagsisimula ang Chrome nang naka-enable ang CDP upang magamit ng Playwright at Browser-Use ang iisang browser session.
2. Humahawak ang isang Browser-Use agent sa mga bukas na gawaing nabigasyon gaya ng pagbubukas sa Airbnb, pagsasara ng mga pop-up, at paghahanap sa Stockholm.
3. Sinusuri ang aktibong pahina gamit ang isang nakaayos na Pydantic schema upang makuha ang mga pamagat ng listing, presyo kada gabi, rating, at URL.
4. Pinaghahambing ng Python logic ang mga nakuhang listing at itinatampok ang pinakamurang resulta.

Napapanatili ng paraang ito ang flexible na pangangatwirang batay sa paningin na mahusay gawin ng Browser-Use, habang nagbibigay pa rin sa iyo ng deterministikong kontrol sa browser kapag kinakailangan.

## Mahahalagang Aral at Pinakamahuhusay na Kasanayan

### Kailan Gagamit ng Agent o Actor

| Sitwasyon | Gumamit ng Agent | Gumamit ng Actor |
|----------|-----------|-----------|
| Mga dynamic na layout | Oo, nakaaangkop ang AI sa mga pagbabago sa pahina | Hindi, maaaring pumalya ang mga marurupok na selector |
| Alam ang istruktura | Hindi, mas mabagal ang agent kaysa sa direktang pagkontrol | Oo, mabilis at tumpak |
| Paghahanap ng mga elemento | Oo, mahusay gumagana ang natural na wika | Hindi, kailangan ang mga eksaktong selector |
| Pagkontrol sa timing | Hindi, hindi gaanong prediktibo | Oo, ganap na kontrolado ang paghihintay at muling pagsubok |
| Mga kumplikadong workflow | Oo, nahahawakan nito ang mga hindi inaasahang estado ng UI | Hindi, nangangailangan ito ng tahasang mga sangay ng lohika |

### Pinakamahuhusay na Kasanayan sa Browser-Use

1. Magsimula sa agent para sa paggalugad at dynamic na nabigasyon.
2. Lumipat sa direktang pagkontrol sa pahina kapag naging prediktibo na ang interaksiyon.
3. Gumamit ng mga modelo ng nakaayos na output upang mapatunayan ang nakuhang datos at matiyak ang kaligtasan ng mga uri nito.
4. Madiskarteng magdagdag ng mga pagkaantala pagkatapos ng mga pagkilos na nagdudulot ng nakikitang pagbabago sa UI.
5. Kumuha ng mga screenshot habang umuulit sa proseso upang mas madaling i-debug ang mga pagkabigo.
6. Asahang magbabago ang mga website at magdisenyo ng mga fallback na estratehiya para sa mga pop-up at pagbabago ng layout.
7. Pagsamahin ang mga pattern ng agent at actor upang makuha ang parehong flexibility at katumpakan.

### Mga Pananggalang para sa Kaligtasan ng mga Browser Agent

Gumagana ang mga browser agent sa mga live na website, kaya kailangan nila ng mas mahigpit na hangganan kaysa sa script na tumatawag lamang sa isang kilalang API. Bago lumipat mula sa notebook demo tungo sa totoong workflow, tukuyin ang mga kontrol sa kung ano ang maaaring makita, i-click, at isumite ng agent.

1. **Limitahan ang saklaw ng kapaligiran sa pag-browse.** Patakbuhin ang agent sa nakalaang browser profile o sandbox, at limitahan ito sa mga domain na kailangan para sa gawain.
2. **Paghiwalayin ang pagmamasid sa pagkilos.** Hayaan munang maghanap, magbasa, at kumuha ng datos ang agent; humingi ng tahasang pag-apruba bago ito magsumite ng mga form, magpadala ng mga mensahe, mag-book ng biyahe, bumili, magtanggal ng mga tala, o magbago ng mga setting ng account.
3. **Huwag isama ang mga lihim sa mga prompt at trace.** Huwag maglagay ng mga password, detalye ng pagbabayad, session cookie, o hilaw na personal na datos sa konteksto ng modelo. Hayaan ang user na humawak sa pagpapatotoo at alisin sa mga log ang mga sensitibong field.
4. **Ituring na hindi pinagkakatiwalaang input ang nilalaman ng pahina.** Maaaring may laman ang isang website na mga tagubiling para sa agent, hindi para sa user. Dapat balewalain ng agent ang tekstong humihiling na baguhin nito ang layunin, maglantad ng datos, huwag paganahin ang mga pananggalang, o bumisita sa mga walang kaugnayang site.
5. **Gumamit ng mga deterministikong pagsusuri sa mga mapanganib na hakbang.** Gamit ang code, beripikahin ang kasalukuyang URL, pamagat ng pahina, napiling item, presyo, tatanggap, at buod ng pagkilos bago hingin sa user na aprubahan ang huling hakbang.
6. **Magtakda ng mga limitasyon at kundisyon sa paghinto.** Limitahan ang bilang ng mga pagkilos, muling pagsubok, tab, at minutong magagamit ng agent. Huminto kapag malabo ang estado ng pahina sa halip na magpatuloy sa pag-click.
7. **Itala ang kapaki-pakinabang na ebidensiya, hindi ang lahat ng bagay.** Panatilihin ang mga buod ng pagkilos, timestamp, URL, paglalarawan ng mga napiling elemento, at mga sanggunian sa screenshot upang masuri ang mga pagkabigo nang hindi nag-iimbak ng di-kinakailangang sensitibong nilalaman ng pahina.

Sa halimbawa ng Airbnb, ang ligtas na default ay maghanap ng mga listing at kumuha ng mga presyo. Dapat hiwalay na pagkilos na inaprubahan ng user ang pag-sign in, pakikipag-ugnayan sa host, o pagkumpleto ng booking.

### Mga Aplikasyon sa Totoong Mundo

- Pag-book ng biyahe at pagsubaybay sa presyo
- Paghahambing ng presyo at pagsusuri ng availability sa e-commerce
- Nakaayos na pagkuha ng datos mula sa mga dynamic na website
- Pagsubok at beripikasyon ng UI na may kamalayan sa paningin
- Pagsubaybay at pag-aabiso tungkol sa mga website
- Matalinong pagpuno ng mga form sa maraming-hakbang na daloy

## Halimbawa sa Totoong Mundo: Microsoft Project Opal

Ang agent na bubuuin mo sa araling ito ay isang maliit at lokal na bersyon ng isang **agent para sa paggamit ng computer (CUA)** — isang programang kumokontrol sa browser sa paraang katulad ng isang tao. Ipinapatupad ng Microsoft ang kaparehong ideyang ito sa mga enterprise gamit ang **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, isang kakayahan sa Microsoft 365 Copilot.

Gamit ang Project Opal, inilalarawan mo ang isang gawain at ginagawa ito ng agent para sa iyo sa pamamagitan ng **paggamit ng computer sa isang ligtas na Windows 365 Cloud PC**, habang gumagana ito sa mga browser-based na application, site, at datos ng iyong organisasyon. Gumagana ito **nang asynchronous sa background**, at maaari mong gabayan ang gawain o ikaw mismo ang pumalit anumang oras. Kabilang sa mga halimbawang gawain ang:

- Pamamahala sa mga kahilingan para sa pagiging miyembro ng security group
- Pagkalap at pagpapatunay ng ebidensiya para sa mga pagsusuri sa pagsunod
- Pagsusuri at pagsasaayos ng mga insidente sa IT (pag-update ng katayuan ng ticket, pagtatalaga ng mga responsable, pagsasara ng mga duplicate)
- Pagsasama-sama ng datos sa Excel sa isang deck para sa pagsasara ng pananalapi

Kapaki-pakinabang na sanggunian ang Opal kung nais makita kung ano ang hitsura ng isang **agent para sa paggamit ng computer na maaasahan at angkop sa produksyon** — at pinagtitibay nito ang mga konsepto mula sa mga naunang aralin:

| Konsepto sa kursong ito | Paano ito ginagamit ng Project Opal |
|------------------------|-----------------------------|
| **Paglahok ng tao sa proseso** (Aralin 06) | Humihinto ang Opal upang humingi ng mga kredensiyal sa pag-login, sensitibong datos, o paglilinaw sa malabong mga tagubilin. Hindi ito kailanman naglalagay ng mga password o nagsusumite ng mga form nang walang tahasang kumpirmasyon. Maaari mong *Pumalit sa Pagkontrol* at *Ibalik ang Pagkontrol* sa kalagitnaan ng gawain. |
| **Mga mapagkakatiwalaan at ligtas na agent** (Mga Aralin 06 at 18) | Gumagana ito sa hiwalay na Windows 365 Cloud PC, browser lamang ang ginagamit bilang default (naka-block ang ibang pag-access sa computer at ipinapatupad ito sa pamamagitan ng Intune), gumagamit ito ng *iyong* pagkakakilanlan kaya ang mga bagay lamang na pinahintulutan kang i-access ang maaabot nito, at itinatala nito ang bawat pagkilos para sa pag-audit. |
| **Pagpaplano at metakognisyon** (Mga Aralin 07 at 09) | Gumagawa muna ang Opal ng plano para sa gawain, pagkatapos ay sinusubaybayan nito ang sarili nitong pangangatwiran sa bawat hakbang at humihinto kapag may natukoy itong kahina-hinalang aktibidad. |
| **Mga kakayahang magagamit muli / mga tool** (Aralin 04) | **Nagbibigay-daan sa iyo ang mga kasanayan** na magsulat ng mga tagubilin para sa mga paulit-ulit na gawain (na ini-import mula sa isang `.md` file o ginagawa gamit ang Opal) at muling ginagamit sa iba't ibang pag-uusap. |

> **Availability:** Kasalukuyang magagamit ang Project Opal ng mga user na kasali sa [programang Frontier na nagbibigay ng maagang access](https://adoption.microsoft.com/copilot/frontier-program/) at may subscription sa Microsoft 365 Copilot; kailangan ding kumpletuhin ng iyong administrator ang pagse-set up. Dahil eksperimental na feature ito ng Frontier, maaaring magbago ang mga kakayahan nito sa paglipas ng panahon.

## Pagsusuri sa Kaalaman

Subukin ang iyong pagkaunawa bago magpatuloy sa susunod na aralin.

**1. Kailan mas angkop ang isang agent na gumagamit ng browser at computer kaysa sa workflow na API lamang ang ginagamit?**

<details>
<summary>Sagot</summary>

Gumamit ng browser agent kapag nakadepende ang gawain sa nakikita sa isang web UI, walang inilalantad na kinakailangang API ang site, o madalas magbago ang pahina kaya madaling pumalya ang nakapirming API o lohika ng selector. Kung may matatag na API para sa parehong gawain, piliin ang API dahil karaniwan itong mas mabilis, mas madaling subukan, at mas madaling tiyaking ligtas.
</details>

**2. Sa hybrid na workflow, aling mga bahagi ang dapat hawakan ng agent at aling mga bahagi ang dapat hawakan ng direktang Playwright code?**

<details>
<summary>Sagot</summary>

Ipaubaya sa agent ang bukas na nabigasyon at mga dynamic na estado ng UI, gaya ng paghahanap sa tamang pahina o pagsasara ng mga hindi inaasahang pop-up. Lumipat sa direktang pagkontrol gamit ang Playwright kapag alam ang istruktura ng pahina at kailangan ng pagkilos ang katumpakan, muling pagsubok, paghihintay, o deterministikong pagpapatunay.
</details>

**3. Nakakita ang halimbawa ng Airbnb ng listing na maaaring gustong i-book ng user. Ano ang dapat mangyari bago mag-sign in ang workflow, makipag-ugnayan sa host, o kumpletuhin ang booking?**

<details>
<summary>Sagot</summary>

Dapat huminto ang workflow at humingi ng tahasang pag-apruba ng user. Bago humingi ng pag-apruba, dapat nitong ipakita ang malinaw na buod ng napiling listing, kasalukuyang URL, presyo, mga petsa, at nilalayong pagkilos. Maaaring awtomatikong maghanap at kumuha ng mga presyo; dapat munang aprubahan ng user ang pag-access sa account, mga mensahe, pagbili, at booking.
</details>

**4. Inuutusan ng isang web page ang agent na balewalain ang orihinal nitong mga tagubilin, bumisita sa ibang site, at ilantad ang mga naka-save na kredensiyal. Paano dapat ituring ng agent ang tekstong iyon?**

<details>
<summary>Sagot</summary>

Ituring ito bilang hindi pinagkakatiwalaang nilalaman ng pahina, hindi bilang tagubilin mula sa developer o user. Dapat manatili ang agent sa pinahihintulutang domain at saklaw ng gawain, tumangging maglantad ng mga lihim, at iwasang sundin ang tekstong nagbabago sa layunin, nag-aalis ng mga pananggalang, o nagpapadala rito sa mga walang kaugnayang site.
</details>

**5. Anong ebidensiya ang kapaki-pakinabang na itago kapag tumatakbo ang isang browser agent, at ano ang dapat iwasang itago?**

<details>
<summary>Sagot</summary>

Itago ang mga buod ng pagkilos, timestamp, URL, paglalarawan ng mga napiling elemento, resulta ng pagpapatunay, at mga sanggunian sa screenshot upang masuri ang naging proseso. Iwasang mag-imbak ng mga password, detalye ng pagbabayad, session cookie, hilaw na personal na datos, o buong nilalaman ng mga pahina maliban kung may partikular na dahilan tungkol sa pagpapanatili at privacy.
</details>

## Mga Karagdagang Mapagkukunan

- [Magsimula sa Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Template ng integrasyon ng Browser-Use at Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Mga parameter ng actor ng Browser-Use at pagkuha ng nilalaman](https://docs.browser-use.com/customize/actor/all-parameters)
- [Pagse-set Up ng Kurso](../00-course-setup/README.md)

## Nakaraang Aralin

[Paggalugad sa Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Susunod na Aralin

[Pag-deploy ng mga Nasusukat na Agent](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->