[![Paano Magdisenyo ng Mahuhusay na AI Agent](../../../translated_images/tl/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(I-click ang larawan sa itaas upang panoorin ang video ng araling ito)_
# Mga Prinsipyo sa Disenyong Agentic ng AI

## Panimula

Maraming paraan para pag-isipan kung paano bumuo ng mga Agentic System. Dahil tampok ng disenyo ng Generative AI ang kalabuan, at hindi ito isang depekto, kung minsan ay mahirap malaman ng mga engineer kung saan magsisimula. Gumawa kami ng hanay ng mga prinsipyong nakasentro sa tao para sa disenyo ng UX, upang matulungan ang mga developer na bumuo ng mga agentic system na nakatuon sa customer at tumutugon sa mga pangangailangan ng kanilang negosyo. Hindi nagtatakda ng iisang arkitektura ang mga prinsipyong ito; sa halip, nagsisilbi ang mga ito bilang panimulang punto para sa mga team na tumutukoy at bumubuo ng mga karanasan gamit ang agent.

Sa pangkalahatan, dapat gawin ng mga agent ang sumusunod:

- Palawakin at palakasin ang mga kakayahan ng tao (pagbuo ng mga ideya, paglutas ng problema, pag-automate, atbp.)
- Punan ang mga kakulangan sa kaalaman (tulungan akong maging pamilyar sa mga larangan ng kaalaman, pagsasalin, atbp.)
- Padaliin at suportahan ang pakikipagtulungan sa paraang gusto nating makipagtrabaho sa iba bilang mga indibidwal
- Tulungan tayong maging mas mahusay na bersyon ng ating sarili (hal., life coach/tagapamahala ng gawain, tumutulong sa atin na matuto ng mga kasanayan sa pagkontrol ng damdamin at pagiging mulat sa kasalukuyan, at magpatatag ng loob, atbp.)

## Saklaw ng Araling Ito

- Ano ang mga Prinsipyo sa Disenyong Agentic
- Ano ang ilang gabay na dapat sundin sa pagpapatupad ng mga prinsipyong ito sa disenyo
- Ano ang ilang halimbawa ng paggamit sa mga prinsipyo sa disenyo

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

1. Ipaliwanag kung ano ang mga Prinsipyo sa Disenyong Agentic
2. Ipaliwanag ang mga gabay sa paggamit ng mga Prinsipyo sa Disenyong Agentic
3. Unawain kung paano bumuo ng agent gamit ang mga Prinsipyo sa Disenyong Agentic

## Ang mga Prinsipyo sa Disenyong Agentic

![Mga Prinsipyo sa Disenyong Agentic](../../../translated_images/tl/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Ahente (Espasyo)

Ito ang kapaligirang ginagalawan ng agent. Gabay ang mga prinsipyong ito sa pagdidisenyo natin ng mga agent para makipag-ugnayan sa pisikal at digital na mundo.

- **Pag-uugnay, hindi pagpapalit** – tumulong na pag-ugnayin ang mga tao sa ibang tao, kaganapan, at kaalamang maaaring aksiyunan upang mapadali ang pagtutulungan at koneksiyon.
- Tumutulong ang mga agent na pag-ugnayin ang mga kaganapan, kaalaman, at tao.
- Mas pinaglalapit ng mga agent ang mga tao. Hindi idinisenyo ang mga ito para palitan o maliitin ang mga tao.
- **Madaling ma-access ngunit paminsan-minsang hindi nakikita** – kadalasang gumagana sa background ang agent at nagbibigay lamang sa atin ng banayad na pahiwatig kapag makabuluhan at naaangkop ito.
  - Madaling mahanap at ma-access ng mga awtorisadong user ang agent sa anumang device o platform.
  - Sinusuportahan ng agent ang mga multimodal na input at output (tunog, boses, teksto, atbp.).
  - Maayos na nakalilipat ang agent sa pagitan ng foreground at background, at sa pagitan ng maagap at reaktibong pagkilos, batay sa pagtukoy nito sa mga pangangailangan ng user.
  - Maaaring gumana ang agent nang hindi nakikita, ngunit malinaw sa user at kontrolado niya ang proseso nito sa background at pakikipagtulungan nito sa iba pang Agent.

### Ahente (Panahon)

Ganito gumagana ang agent sa paglipas ng panahon. Gabay ang mga prinsipyong ito sa pagdidisenyo natin ng mga agent na nakikipag-ugnayan sa nakaraan, kasalukuyan, at hinaharap.

- **Nakaraan**: Pagninilay sa kasaysayang sumasaklaw kapwa sa kalagayan at konteksto.
  - Nagbibigay ang agent ng mas may-kaugnayang resulta batay sa pagsusuri ng mas mayamang makasaysayang datos, hindi lamang sa kaganapan, mga tao, o kalagayan.
  - Iniuugnay ng agent ang mga pangyayari noon at aktibong ginugunita ang nakaraan upang makibahagi sa mga sitwasyon sa kasalukuyan.
- **Kasalukuyan**: Pagbibigay ng banayad na pahiwatig sa halip na simpleng pag-abiso.
  - Gumagamit ang agent ng komprehensibong paraan ng pakikipag-ugnayan sa mga tao. Kapag may nangyari, hindi lamang basta nagpapadala ng abiso o iba pang pormal na mensahe ang Agent. Maaari nitong pasimplehin ang mga hakbang o gumawa ng mga pahiwatig nang pabago-bago upang ituon ang pansin ng user sa tamang sandali.
  - Nagbibigay ang agent ng impormasyon batay sa konteksto ng kapaligiran, mga pagbabagong panlipunan at pangkultura, at layunin ng user.
  - Maaaring unti-unting magbago ang pakikipag-ugnayan sa agent/at lumago tungo sa mas masalimuot na antas upang bigyang-kakayahan ang mga user sa pangmatagalan.
- **Hinaharap**: Umaangkop at umuunlad.
  - Umaangkop ang agent sa iba’t ibang device, platform, at modality.
  - Umaangkop ang agent sa gawi at mga pangangailangan sa accessibility ng user, at malaya itong mako-customize.
  - Nahuhubog at umuunlad ang agent sa pamamagitan ng tuloy-tuloy na pakikipag-ugnayan sa user.

### Ahente (Ubod)

Ito ang mahahalagang bahagi ng ubod ng disenyo ng isang agent.

- **Tanggapin ang kawalang-katiyakan ngunit magtatag ng tiwala**.
  - Inaasahan ang tiyak na antas ng kawalang-katiyakan sa Agent. Mahalagang bahagi ng disenyo ng agent ang kawalang-katiyakan.
  - Mga saligang bahagi ng disenyo ng Agent ang tiwala at pagiging malinaw.
  - Nasa mga tao ang kontrol kung kailan naka-on/naka-off ang Ahente, at malinaw na nakikita sa lahat ng oras ang katayuan ng Ahente.

## Mga Gabay sa Pagpapatupad ng mga Prinsipyong Ito

Kapag ginagamit mo ang mga naunang prinsipyo sa disenyo, sundin ang mga gabay na ito:

1. **Pagiging malinaw**: Ipaalam sa user na may AI na ginagamit, kung paano ito gumagana (kabilang ang mga nagawa nito noon), at kung paano magbigay ng feedback at magbago ng system.
2. **Kontrol**: Bigyang-daan ang user na mag-customize, magtakda ng mga kagustuhan at mag-personalize, at magkaroon ng kontrol sa system at mga katangian nito (kabilang ang kakayahang magpabura ng impormasyon).
3. **Pagiging pare-pareho**: Sikaping magbigay ng pare-parehong multimodal na karanasan sa iba’t ibang device at endpoint. Gumamit ng pamilyar na mga elemento ng UI/at UX kung maaari (hal., icon ng mikropono para sa pakikipag-ugnayan gamit ang boses) at bawasan hangga’t maaari ang bigat sa pag-iisip ng customer (hal., sikaping maging maikli ang mga sagot at gumamit ng mga pantulong na biswal at nilalamang ‘Matuto Nang Higit Pa’).

## Paano Magdisenyo ng Travel Agent Gamit ang mga Prinsipyo at Gabay na Ito

Ipagpalagay na nagdidisenyo ka ng Travel Agent. Narito kung paano mo mapag-iisipang gamitin ang mga Prinsipyo at Gabay sa Disenyo:

1. **Pagiging malinaw** – Ipaalam sa user na AI-enabled na Agent ang Travel Agent. Magbigay ng ilang pangunahing tagubilin kung paano magsimula (hal., mensaheng “Hello” at mga halimbawang prompt). Idokumento ito nang malinaw sa page ng produkto. Ipakita ang listahan ng mga prompt na naitanong na ng user. Ipaliwanag nang malinaw kung paano magbigay ng feedback (thumbs up at thumbs down, button na Send Feedback, atbp.). Ipaliwanag nang malinaw kung may mga limitasyon sa paggamit o paksa ang Agent.
2. **Kontrol** – Tiyaking malinaw kung paano mababago ng user ang Agent pagkatapos itong malikha, gamit ang mga bagay tulad ng System Prompt. Bigyang-daan ang user na piliin kung gaano kahaba ang mga sagot ng Agent, ang estilo nito sa pagsulat, at anumang limitasyon sa mga paksang hindi nito dapat talakayin. Payagan ang user na tingnan at burahin ang anumang kaugnay na file o datos, prompt, at nakaraang pag-uusap.
3. **Pagiging pare-pareho** – Tiyaking pamantayan at madaling makilala ang mga icon para sa Share Prompt, pagdaragdag ng file o larawan, at pag-tag ng tao o bagay. Gamitin ang icon ng paperclip para ipahiwatig ang pag-upload ng file/o pagbabahagi nito sa Agent, at ang icon ng larawan para ipahiwatig ang pag-upload ng graphics.

## Mga Halimbawang Code

Gamitin ang parehong pag-sign in sa CLI, proyekto sa Foundry, at pag-deploy ng modelo gaya sa Aralin 01 at 02. Kung magkaroon ng error sa kredensyal, tingnan ang [tenant, subscription, at tungkulin sa proyekto](../00-course-setup/README.md#verify-your-setup) bago magpalit ng account.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## May Iba Ka Pa Bang Tanong Tungkol sa mga Pattern ng Disenyong Agentic ng AI?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agents.

## Mga Karagdagang Mapagkukunan

- <a href="https://openai.com" target="_blank">Mga Kasanayan sa Pamamahala ng mga Agentic AI System | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Ang Proyekto ng HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Responsible AI Toolbox</a>

## Nakaraang Aralin

[Paggalugad sa mga Agentic Framework](../02-explore-agentic-frameworks/README.md)

## Susunod na Aralin

[Pattern ng Disenyo sa Paggamit ng Tool](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->