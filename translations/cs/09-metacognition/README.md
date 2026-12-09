[![Návrh multiagentních systémů](../../../translated_images/cs/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_
# Metakognice v agentech AI

## Úvod

[Python notebook](./code_samples/09-python-agent-framework.ipynb) běží v projektu Foundry pomocí přihlášení přes CLI. Postupujte podle [nastavení kurzu](../00-course-setup/README.md#verify-your-setup); klíč API uvedený v samostatném příkladu níže není pro notebook potřeba.

Vítejte v lekci o metakognici v agentech AI! Tato kapitola je určena začátečníkům, které zajímá, jak mohou agenti AI přemýšlet o vlastních myšlenkových procesech. Na konci této lekce budete rozumět klíčovým konceptům a získáte praktické příklady, které vám pomohou uplatnit metakognici při návrhu agentů AI.

## Cíle výuky

Po dokončení této lekce budete umět:

1. Porozumět důsledkům smyček uvažování v definicích agentů.
2. Používat techniky plánování a vyhodnocování, které pomáhají agentům provádět samoopravy.
3. Vytvářet vlastní agenty schopné upravovat kód za účelem plnění úkolů.

## Úvod do metakognice

Metakognice označuje kognitivní procesy vyššího řádu, které zahrnují přemýšlení o vlastním přemýšlení. U agentů AI to znamená schopnost vyhodnocovat a upravovat své činnosti na základě sebeuvědomění a minulých zkušeností. Metakognice neboli „přemýšlení o přemýšlení“ je důležitým konceptem při vývoji agentních systémů AI. Zahrnuje schopnost systémů AI uvědomovat si vlastní interní procesy a monitorovat, regulovat a odpovídajícím způsobem přizpůsobovat své chování. Podobně jako když čteme situaci v místnosti nebo se díváme na problém. Toto sebeuvědomění může systémům AI pomoci lépe se rozhodovat, rozpoznávat chyby a postupem času zlepšovat jejich výkon – což opět souvisí s Turingovým testem a debatou o tom, zda AI převezme vládu.

V kontextu agentních systémů AI může metakognice pomoci řešit několik problémů, například:
- Transparentnost: Zajistit, aby systémy AI dokázaly vysvětlit své uvažování a rozhodnutí.
- Uvažování: Zlepšit schopnost systémů AI syntetizovat informace a činit správná rozhodnutí.
- Adaptace: Umožnit systémům AI přizpůsobovat se novým prostředím a měnícím se podmínkám.
- Vnímání: Zlepšit přesnost, s jakou systémy AI rozpoznávají a interpretují data ze svého prostředí.

### Co je metakognice?

Metakognice neboli „přemýšlení o přemýšlení“ je kognitivní proces vyššího řádu, který zahrnuje sebeuvědomění a seberegulaci vlastních kognitivních procesů. V oblasti AI umožňuje metakognice agentům vyhodnocovat a přizpůsobovat své strategie a činnosti, což vede ke zlepšení schopností řešit problémy a rozhodovat se. Díky porozumění metakognici můžete navrhovat agenty AI, kteří jsou nejen inteligentnější, ale také přizpůsobivější a efektivnější. Při skutečné metakognici byste viděli, jak AI výslovně uvažuje o vlastním uvažování.

Příklad: „Upřednostnil jsem levnější lety, protože… Možná mi unikají přímé lety, tak to znovu prověřím.“
Sleduje, jak nebo proč zvolil určitou trasu.
- Zaznamená, že udělal chyby, protože se příliš spoléhal na uživatelské preference z minulosti, a proto upraví svou strategii rozhodování, nejen konečné doporučení.
- Odhaluje vzorce, například: „Kdykoli uživatel zmíní, že je ‚příliš mnoho lidí‘, neměl bych pouze vyřadit některé atrakce, ale také se zamyslet nad tím, že můj způsob výběru ‚nejlepších atrakcí‘ je chybný, pokud je vždy řadím podle oblíbenosti.“

### Důležitost metakognice v agentech AI

Metakognice hraje při návrhu agentů AI zásadní roli z několika důvodů:

![Důležitost metakognice](../../../translated_images/cs/importance-of-metacognition.b381afe9aae352f7.webp)

- Sebereflexe: Agenti mohou hodnotit svůj vlastní výkon a rozpoznávat oblasti, které je třeba zlepšit.
- Přizpůsobivost: Agenti mohou upravovat své strategie na základě minulých zkušeností a měnícího se prostředí.
- Oprava chyb: Agenti mohou samostatně odhalovat a opravovat chyby, což vede k přesnějším výsledkům.
- Správa zdrojů: Agenti mohou plánováním a vyhodnocováním svých činností optimalizovat využití zdrojů, jako je čas a výpočetní výkon.

## Součásti agenta AI

Než se pustíme do metakognitivních procesů, je důležité porozumět základním součástem agenta AI. Agent AI se obvykle skládá z:

- Persony: Osobnost a charakteristiky agenta, které určují, jak komunikuje s uživateli.
- Nástroje: Schopnosti a funkce, které agent může vykonávat.
- Dovednosti: Znalosti a odborné schopnosti, které agent má.

Tyto součásti společně tvoří „jednotku odborných znalostí“, která může provádět konkrétní úkoly.

**Příklad**:
Představte si cestovní agenturu, jejíž agenti nejen plánují vaši dovolenou, ale také upravují svou trasu na základě aktuálních dat a zkušeností z cest předchozích zákazníků.

### Příklad: Metakognice ve službě cestovního agenta

Představte si, že navrhujete službu cestovního agenta využívající AI. Tento agent „Travel Agent“ pomáhá uživatelům plánovat dovolenou. Aby bylo možné uplatnit metakognici, musí Travel Agent vyhodnocovat a upravovat své činnosti na základě sebeuvědomění a minulých zkušeností. Metakognice by se mohla uplatnit například takto:

#### Aktuální úkol

Aktuálním úkolem je pomoci uživateli naplánovat cestu do Paříže.

#### Kroky k dokončení úkolu

1. **Zjištění preferencí uživatele**: Zeptejte se uživatele na termín cesty, rozpočet, zájmy (např. muzea, kuchyně, nakupování) a případné konkrétní požadavky.
2. **Získání informací**: Vyhledejte možnosti letů, ubytování, atrakce a restaurace, které odpovídají preferencím uživatele.
3. **Vytvoření doporučení**: Připravte osobní itinerář s podrobnostmi o letech, rezervacemi hotelů a navrhovanými aktivitami.
4. **Úprava na základě zpětné vazby**: Požádejte uživatele o zpětnou vazbu k doporučením a proveďte potřebné úpravy.

#### Potřebné zdroje

- Přístup k databázím rezervací letenek a hotelů.
- Informace o pařížských atrakcích a restauracích.
- Údaje o zpětné vazbě uživatelů z předchozích interakcí.

#### Zkušenosti a sebereflexe

Travel Agent využívá metakognici k vyhodnocování svého výkonu a učení z minulých zkušeností. Například:

1. **Analýza zpětné vazby od uživatelů**: Travel Agent prohlíží zpětnou vazbu uživatelů, aby zjistil, která doporučení byla dobře přijata a která ne. Podle toho upravuje budoucí návrhy.
2. **Přizpůsobivost**: Pokud uživatel v minulosti zmínil, že nemá rád přeplněná místa, Travel Agent se v budoucnu vyhne doporučování oblíbených turistických míst v době špičky.
3. **Oprava chyb**: Pokud Travel Agent při minulé rezervaci udělal chybu, například navrhl hotel, který byl plně obsazený, naučí se před vytvářením doporučení důkladněji ověřovat dostupnost.

#### Praktický příklad pro vývojáře

Zjednodušený příklad kódu Travel Agent s uplatněním metakognice může vypadat takto:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Proč na metakognici záleží

- **Sebereflexe**: Agenti mohou analyzovat svůj výkon a rozpoznávat oblasti, které je třeba zlepšit.
- **Přizpůsobivost**: Agenti mohou upravovat strategie na základě zpětné vazby a měnících se podmínek.
- **Oprava chyb**: Agenti mohou samostatně odhalovat a opravovat chyby.
- **Správa zdrojů**: Agenti mohou optimalizovat využívání zdrojů, jako je čas a výpočetní výkon.

Díky uplatnění metakognice může Travel Agent poskytovat osobnější a přesnější cestovní doporučení, a tím zlepšovat celkový uživatelský zážitek.

---

## 2. Plánování v agentech

Plánování je zásadní součástí chování agentů AI. Zahrnuje vytyčení kroků potřebných k dosažení cíle s ohledem na aktuální stav, zdroje a možné překážky.

### Prvky plánování

- **Aktuální úkol**: Jasně definujte úkol.
- **Kroky k dokončení úkolu**: Rozdělte úkol na zvládnutelné kroky.
- **Potřebné zdroje**: Určete nezbytné zdroje.
- **Zkušenosti**: Při plánování využijte zkušenosti z minulosti.

**Příklad**:
Zde jsou kroky, které musí Travel Agent podniknout, aby uživateli účinně pomohl naplánovat cestu:

### Kroky pro Travel Agent

1. **Zjištění preferencí uživatele**
   - Požádejte uživatele o podrobnosti týkající se termínu cesty, rozpočtu, zájmů a případných konkrétních požadavků.
   - Příklady: „Kdy plánujete cestovat?“ „Jaké je rozmezí vašeho rozpočtu?“ „Jaké aktivity si na dovolené užíváte?“

2. **Získání informací**
   - Vyhledejte vhodné možnosti cestování na základě preferencí uživatele.
   - **Lety**: Vyhledejte dostupné lety v rámci rozpočtu uživatele a v preferovaných termínech cesty.
   - **Ubytování**: Najděte hotely nebo pronajímané objekty, které odpovídají preferencím uživatele, pokud jde o lokalitu, cenu a vybavení.
   - **Atrakce a restaurace**: Určete oblíbené atrakce, aktivity a možnosti stravování odpovídající zájmům uživatele.

3. **Vytvoření doporučení**
   - Sestavte z získaných informací osobní itinerář.
   - Uveďte podrobnosti, jako jsou možnosti letů, rezervace hotelů a navrhované aktivity, a doporučení přizpůsobte preferencím uživatele.

4. **Předložení itineráře uživateli**
   - Sdílejte navrhovaný itinerář s uživatelem, aby si ho mohl prohlédnout.
   - Příklad: „Tady je navrhovaný itinerář vaší cesty do Paříže. Obsahuje podrobnosti o letech, rezervace hotelů a seznam doporučených aktivit a restaurací. Dejte mi vědět, co si o něm myslíte!“

5. **Shromáždění zpětné vazby**
   - Požádejte uživatele o zpětnou vazbu k navrhovanému itineráři.
   - Příklady: „Vyhovují vám možnosti letů?“ „Je hotel vhodný pro vaše potřeby?“ „Jsou nějaké aktivity, které byste chtěli přidat nebo odebrat?“

6. **Úprava na základě zpětné vazby**
   - Upravte itinerář na základě zpětné vazby uživatele.
   - Proveďte potřebné změny v doporučeních letů, ubytování a aktivit, aby lépe odpovídala preferencím uživatele.

7. **Závěrečné potvrzení**
   - Předložte uživateli aktualizovaný itinerář k závěrečnému potvrzení.
   - Příklad: „Provedl jsem úpravy na základě vaší zpětné vazby. Tady je aktualizovaný itinerář. Vypadá všechno dobře?“

8. **Rezervace a potvrzení**
   - Jakmile uživatel itinerář schválí, pokračujte rezervací letů, ubytování a případných předem naplánovaných aktivit.
   - Odešlete uživateli podrobnosti potvrzení.

9. **Průběžná podpora**
   - Zůstaňte k dispozici a pomáhejte uživateli se všemi změnami nebo dalšími požadavky před cestou i během ní.
   - Příklad: „Pokud budete během cesty potřebovat další pomoc, neváhejte se na mě kdykoli obrátit!“

### Ukázka interakce

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Korektivní systém RAG

Nejprve si vysvětleme rozdíl mezi nástrojem RAG a předběžným načítáním kontextu.

![RAG vs. načítání kontextu](../../../translated_images/cs/rag-vs-context.9eae588520c00921.webp)

### Generování s podporou vyhledávání (RAG)

RAG kombinuje systém vyhledávání s generativním modelem. Po zadání dotazu systém vyhledávání načte relevantní dokumenty nebo data z externího zdroje a tyto získané informace se použijí k rozšíření vstupu generativního modelu. Model tak může vytvářet přesnější odpovědi, které lépe odpovídají kontextu.

V systému RAG agent získává relevantní informace z báze znalostí a používá je k vytváření vhodných odpovědí nebo akcí.

### Přístup korektivního RAG

Přístup korektivního RAG se zaměřuje na využití technik RAG k opravě chyb a zvýšení přesnosti agentů AI. Zahrnuje:

1. **Technika tvorby promptů**: Použití konkrétních promptů, které agenta navedou k získání relevantních informací.
2. **Nástroj**: Implementace algoritmů a mechanismů, které agentovi umožní vyhodnotit relevanci získaných informací a vytvářet přesné odpovědi.
3. **Vyhodnocování**: Průběžné hodnocení výkonu agenta a provádění úprav ke zvýšení jeho přesnosti a efektivity.

#### Příklad: Korektivní RAG ve vyhledávacím agentovi

Uvažujme vyhledávacího agenta, který získává informace z webu, aby odpovídal na dotazy uživatelů. Přístup korektivního RAG může zahrnovat:

1. **Technika tvorby promptů**: Tvorbu vyhledávacích dotazů na základě zadání uživatele.
2. **Nástroj**: Použití algoritmů zpracování přirozeného jazyka a strojového učení k řazení a filtrování výsledků vyhledávání.
3. **Vyhodnocování**: Analýzu zpětné vazby uživatelů za účelem odhalení a opravy nepřesností v získaných informacích.

### Korektivní RAG v Travel Agent

Korektivní RAG (generování s podporou vyhledávání) zlepšuje schopnost AI vyhledávat a generovat informace a zároveň opravovat případné nepřesnosti. Podívejme se, jak může Travel Agent využívat přístup korektivního RAG k poskytování přesnějších a relevantnějších cestovních doporučení.

Zahrnuje:

- **Technika tvorby promptů:** Použití konkrétních promptů, které agenta navedou k získání relevantních informací.
- **Nástroj:** Implementace algoritmů a mechanismů, které agentovi umožní vyhodnotit relevanci získaných informací a vytvářet přesné odpovědi.
- **Vyhodnocování:** Průběžné hodnocení výkonu agenta a provádění úprav ke zvýšení jeho přesnosti a efektivity.

#### Kroky pro zavedení korektivního RAG v Travel Agent

1. **Úvodní interakce s uživatelem**
   - Travel Agent zjistí úvodní preference uživatele, například cílovou destinaci, termín cesty, rozpočet a zájmy.
   - Příklad:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Získání informací**
   - Travel Agent získá informace o letech, ubytování, atrakcích a restauracích na základě preferencí uživatele.
   - Příklad:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Vytvoření úvodních doporučení**
   - Travel Agent použije získané informace k vytvoření osobního itineráře.
   - Příklad:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Shromáždění zpětné vazby od uživatele**
   - Travel Agent požádá uživatele o zpětnou vazbu k úvodním doporučením.
   - Příklad:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces korektivního RAG**
   - **Technika tvorby promptů**: Travel Agent sestaví nové vyhledávací dotazy na základě zpětné vazby uživatele.
     - Příklad:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Nástroj**: Travel Agent používá algoritmy k řazení a filtrování nových výsledků vyhledávání a klade důraz na relevanci vzhledem ke zpětné vazbě uživatele.
     - Příklad:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vyhodnocování**: Travel Agent průběžně posuzuje relevanci a přesnost svých doporučení analýzou zpětné vazby uživatele a prováděním potřebných úprav.
     - Příklad:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktický příklad

Zde je zjednodušený příklad kódu v jazyce Python, který uplatňuje přístup korektivního RAG v Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Předběžné načtení kontextu

Předběžné načtení kontextu zahrnuje načtení relevantního kontextu nebo informací na pozadí do modelu před zpracováním dotazu. Model tak má k těmto informacím přístup od samého začátku, což mu může pomoci vytvářet informovanější odpovědi, aniž by během procesu musel načítat další data.

Zde je zjednodušený příklad toho, jak by mohlo vypadat předběžné načtení kontextu v aplikaci cestovní kanceláře v Pythonu:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Vysvětlení

1. **Inicializace (metoda `__init__`)**: Třída `TravelAgent` předem načte slovník obsahující informace o oblíbených destinacích, jako jsou Paříž, Tokio, New York a Sydney. Tento slovník zahrnuje údaje, jako je země, měna, jazyk a hlavní turistické atrakce jednotlivých destinací.

2. **Načítání informací (metoda `get_destination_info`)**: Když se uživatel dotáže na konkrétní destinaci, metoda `get_destination_info` načte příslušné informace z předem načteného kontextového slovníku.

Díky předběžnému načtení kontextu může aplikace cestovní kanceláře rychle odpovídat na dotazy uživatelů, aniž by musela tyto informace v reálném čase načítat z externího zdroje. Díky tomu je aplikace efektivnější a pohotovější.

### Inicializace plánu pomocí cíle před iterováním

Inicializace plánu pomocí cíle znamená začít s jasně stanoveným záměrem nebo požadovaným výsledkem. Když model tento cíl definuje předem, může jej v průběhu iterativního procesu používat jako vodítko. To pomáhá zajistit, že se každá iterace přiblíží k dosažení požadovaného výsledku, a celý proces je tak efektivnější a lépe zaměřený.

Zde je příklad toho, jak byste mohli před iterováním inicializovat cestovní plán s cílem pro cestovní kancelář v Pythonu:

### Scénář

Cestovní kancelář chce klientovi naplánovat dovolenou na míru. Cílem je vytvořit cestovní itinerář, který co nejvíce uspokojí klienta s ohledem na jeho preference a rozpočet.

### Kroky

1. Definujte preference a rozpočet klienta.
2. Na základě těchto preferencí inicializujte počáteční plán.
3. Opakovaným vylepšováním plánu optimalizujte spokojenost klienta.

#### Kód v Pythonu

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Vysvětlení kódu

1. **Inicializace (metoda `__init__`)**: Třída `TravelAgent` se inicializuje seznamem možných destinací, z nichž každá má atributy, jako je název, cena a typ aktivity.

2. **Inicializace plánu (metoda `bootstrap_plan`)**: Tato metoda vytvoří počáteční cestovní plán na základě preferencí a rozpočtu klienta. Prochází seznam destinací a přidá je do plánu, pokud odpovídají preferencím klienta a vejdou se do rozpočtu.

3. **Porovnávání preferencí (metoda `match_preferences`)**: Tato metoda ověřuje, zda destinace odpovídá preferencím klienta.

4. **Iterování plánu (metoda `iterate_plan`)**: Tato metoda vylepšuje počáteční plán tím, že se pokouší nahradit každou destinaci v plánu vhodnější alternativou s ohledem na preference klienta a omezení rozpočtu.

5. **Výpočet ceny (metoda `calculate_cost`)**: Tato metoda vypočítá celkovou cenu aktuálního plánu, včetně případné nové destinace.

#### Příklad použití

- **Počáteční plán**: Cestovní kancelář vytvoří počáteční plán podle klientových preferencí, mezi něž patří prohlídky památek, a rozpočtu 2000 $.
- **Vylepšený plán**: Cestovní kancelář plán opakovaně upravuje a optimalizuje jej podle preferencí a rozpočtu klienta.

Inicializací plánu s jasným cílem (například co nejvíce uspokojit klienta) a jeho následným vylepšováním může cestovní kancelář vytvořit cestovní itinerář na míru, který je optimalizovaný pro klienta. Tento přístup zajišťuje, že cestovní plán od začátku odpovídá preferencím a rozpočtu klienta a s každou iterací se zlepšuje.

### Využití LLM k přeuspořádání a hodnocení

Velké jazykové modely (LLM) lze použít k přeuspořádání a hodnocení dokumentů nebo vygenerovaných odpovědí na základě jejich relevance a kvality. Funguje to takto:

**Vyhledávání:** Počáteční krok vyhledávání načte sadu kandidátních dokumentů nebo odpovědí na základě dotazu.

**Přeuspořádání:** LLM vyhodnotí tyto kandidáty a přeuspořádá je podle relevance a kvality. Tento krok zajišťuje, že se nejrelevantnější a nejkvalitnější informace zobrazí jako první.

**Hodnocení:** LLM přiřadí každému kandidátovi skóre, které vyjadřuje jeho relevanci a kvalitu. To pomáhá vybrat pro uživatele nejlepší odpověď nebo dokument.

Využitím LLM k přeuspořádání a hodnocení může systém poskytovat přesnější informace, které lépe odpovídají kontextu, a zlepšit tak celkovou uživatelskou zkušenost.

Zde je příklad toho, jak by cestovní kancelář mohla v Pythonu použít velký jazykový model (LLM) k přeuspořádání a hodnocení cestovních destinací podle preferencí uživatele:

#### Scénář – cestování podle preferencí

Cestovní kancelář chce klientovi doporučit nejlepší cestovní destinace podle jeho preferencí. LLM pomůže destinace přeuspořádat a ohodnotit, aby se zobrazily nejvhodnější možnosti.

#### Kroky:

1. Shromážděte preference uživatele.
2. Načtěte seznam možných cestovních destinací.
3. Pomocí LLM přeuspořádejte a ohodnoťte destinace podle preferencí uživatele.

Zde je návod, jak upravit předchozí příklad a použít Azure OpenAI Services:

#### Požadavky

1. Musíte mít předplatné Azure.
2. Vytvořte prostředek Azure OpenAI a získejte klíč API.

#### Ukázkový kód v Pythonu

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Vysvětlení kódu – Preference Booker

1. **Inicializace**: Třída `TravelAgent` se inicializuje seznamem možných cestovních destinací, z nichž každá má atributy, jako je název a popis.

2. **Získávání doporučení (metoda `get_recommendations`)**: Tato metoda vytvoří na základě preferencí uživatele výzvu pro službu Azure OpenAI a odešle požadavek HTTP POST do rozhraní Azure OpenAI API, aby získala přeuspořádané a ohodnocené destinace.

3. **Vytváření výzvy (metoda `generate_prompt`)**: Tato metoda sestaví výzvu pro Azure OpenAI, která obsahuje preference uživatele a seznam destinací. Výzva model navede, aby destinace přeuspořádal a ohodnotil na základě zadaných preferencí.

4. **Volání API**: Knihovna `requests` se používá k odeslání požadavku HTTP POST na koncový bod Azure OpenAI API. Odpověď obsahuje přeuspořádané a ohodnocené destinace.

5. **Příklad použití**: Cestovní kancelář shromáždí preference uživatele (například zájem o prohlídky památek a různorodou kulturu) a pomocí služby Azure OpenAI získá přeuspořádaná a ohodnocená doporučení cestovních destinací.

Nezapomeňte nahradit `your_azure_openai_api_key` skutečným klíčem Azure OpenAI API a `https://your-endpoint.com/...` skutečnou adresou URL koncového bodu vašeho nasazení Azure OpenAI.

Využitím LLM k přeuspořádání a hodnocení může cestovní kancelář klientům poskytovat osobnější a relevantnější doporučení cestovních destinací, a zlepšit tak jejich celkovou zkušenost.

### RAG: technika zadávání výzev versus nástroj

Generování s rozšířeným vyhledáváním (RAG) může při vývoji agentů AI sloužit jako technika zadávání výzev i jako nástroj. Pochopení rozdílu mezi těmito možnostmi vám pomůže využívat RAG ve vašich projektech efektivněji.

#### RAG jako technika zadávání výzev

**Co to je?**

- Jako technika zadávání výzev spočívá RAG ve vytváření konkrétních dotazů nebo výzev, které vedou vyhledávání relevantních informací z rozsáhlého korpusu nebo databáze. Tyto informace se následně použijí k vytvoření odpovědí nebo provedení akcí.

**Jak to funguje:**

1. **Formulace výzev**: Vytvořte dobře strukturované výzvy nebo dotazy podle aktuálního úkolu či vstupu uživatele.
2. **Načtení informací**: Pomocí výzev vyhledejte relevantní data ve stávající znalostní bázi nebo datové sadě.
3. **Vytvoření odpovědi**: Zkombinujte načtené informace s generativními modely AI a vytvořte ucelenou a souvislou odpověď.

**Příklad v cestovní kanceláři**:

- Vstup uživatele: „Chci navštívit muzea v Paříži.“
- Výzva: „Najdi nejlepší muzea v Paříži.“
- Načtené informace: Údaje o muzeu Louvre, Musée d'Orsay atd.
- Vygenerovaná odpověď: „Zde jsou některá z nejlepších muzeí v Paříži: muzeum Louvre, Musée d'Orsay a Centre Pompidou.“

#### RAG jako nástroj

**Co to je?**

- Jako nástroj je RAG integrovaný systém, který automatizuje proces vyhledávání a generování. Vývojáři tak mohou snáze implementovat složité funkce AI, aniž by pro každý dotaz museli ručně vytvářet výzvy.

**Jak to funguje:**

1. **Integrace**: Začleňte RAG do architektury agenta AI, aby mohl automaticky zajišťovat úlohy vyhledávání a generování.
2. **Automatizace**: Nástroj řídí celý proces od přijetí vstupu uživatele až po vytvoření konečné odpovědi, aniž by pro jednotlivé kroky vyžadoval samostatné výzvy.
3. **Efektivita**: Zvyšuje výkon agenta zjednodušením procesu vyhledávání a generování, což umožňuje rychlejší a přesnější odpovědi.

**Příklad v cestovní kanceláři**:

- Vstup uživatele: „Chci navštívit muzea v Paříži.“
- Nástroj RAG: Automaticky načte informace o muzeích a vytvoří odpověď.
- Vygenerovaná odpověď: „Zde jsou některá z nejlepších muzeí v Paříži: muzeum Louvre, Musée d'Orsay a Centre Pompidou.“

### Porovnání

| Aspekt                 | Technika zadávání výzev                                     | Nástroj                                                |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ruční vs. automatické**| Ruční formulace výzev pro každý dotaz.                      | Automatizovaný proces vyhledávání a generování.       |
| **Míra kontroly**       | Poskytuje větší kontrolu nad procesem vyhledávání.          | Zjednodušuje a automatizuje vyhledávání a generování.|
| **Flexibilita**         | Umožňuje přizpůsobit výzvy konkrétním potřebám.             | Efektivnější pro rozsáhlé implementace.               |
| **Složitost**           | Vyžaduje vytváření a dolaďování výzev.                       | Snadněji se integruje do architektury agenta AI.      |

### Praktické příklady

**Příklad techniky zadávání výzev:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Příklad nástroje:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Vyhodnocování relevance

Vyhodnocování relevance je zásadním aspektem výkonu agenta AI. Zajišťuje, že informace načtené a vytvořené agentem jsou pro uživatele vhodné, přesné a užitečné. Podívejme se, jak vyhodnocovat relevanci u agentů AI, včetně praktických příkladů a technik.

#### Klíčové pojmy při vyhodnocování relevance

1. **Vnímání kontextu**:
   - Agent musí porozumět kontextu dotazu uživatele, aby mohl načíst a vytvořit relevantní informace.
   - Příklad: Pokud se uživatel zeptá na „nejlepší restaurace v Paříži“, agent by měl zohlednit jeho preference, například typ kuchyně a rozpočet.

2. **Přesnost**:
   - Informace poskytnuté agentem by měly být věcně správné a aktuální.
   - Příklad: Doporučování aktuálně otevřených restaurací s dobrými recenzemi namísto zastaralých nebo zavřených podniků.

3. **Záměr uživatele**:
   - Agent by měl odvodit záměr uživatele, který se skrývá za dotazem, a poskytnout co nejrelevantnější informace.
   - Příklad: Pokud se uživatel zeptá na „cenově dostupné hotely“, agent by měl upřednostnit levnější možnosti.

4. **Zpětná vazba**:
   - Průběžné shromažďování a analýza zpětné vazby od uživatelů pomáhá agentovi zdokonalovat proces vyhodnocování relevance.
   - Příklad: Zohlednění hodnocení a zpětné vazby uživatelů k předchozím doporučením, které pomůže zlepšit budoucí odpovědi.

#### Praktické techniky pro vyhodnocování relevance

1. **Skórování relevance**:
   - Každé načtené položce přiřaďte skóre relevance podle toho, jak dobře odpovídá dotazu a preferencím uživatele.
   - Příklad:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtrování a řazení**:
   - Vyfiltrujte nerelevantní položky a zbývající seřaďte podle skóre relevance.
   - Příklad:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Zpracování přirozeného jazyka (NLP)**:
   - Použijte techniky NLP k porozumění dotazu uživatele a načtení relevantních informací.
   - Příklad:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Začlenění zpětné vazby od uživatelů**:
   - Shromažďujte zpětnou vazbu uživatelů k poskytnutým doporučením a využívejte ji k úpravě budoucího vyhodnocování relevance.
   - Příklad:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Příklad: Vyhodnocování relevance v cestovní kanceláři

Zde je praktický příklad toho, jak může Travel Agent vyhodnocovat relevanci cestovních doporučení:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Vyhledávání podle záměru

Vyhledávání podle záměru spočívá v porozumění a výkladu skrytého účelu nebo cíle, který stojí za dotazem uživatele, aby bylo možné načíst a vytvořit co nejrelevantnější a nejužitečnější informace. Tento přístup jde nad rámec pouhého porovnávání klíčových slov a zaměřuje se na pochopení skutečných potřeb a kontextu uživatele.

#### Klíčové pojmy při vyhledávání podle záměru

1. **Porozumění záměru uživatele**:
   - Záměr uživatele lze rozdělit do tří hlavních kategorií: informační, navigační a transakční.
     - **Informační záměr**: Uživatel hledá informace o určitém tématu (např. „Která muzea v Paříži jsou nejlepší?“).
     - **Navigační záměr**: Uživatel chce přejít na konkrétní web nebo stránku (např. „Oficiální web muzea Louvre“).
     - **Transakční záměr**: Uživatel chce provést transakci, například rezervovat let nebo uskutečnit nákup (např. „Rezervovat let do Paříže“).

2. **Vnímání kontextu**:
   - Analýza kontextu dotazu uživatele pomáhá přesně určit jeho záměr. Zahrnuje zohlednění předchozích interakcí, preferencí uživatele a konkrétních podrobností aktuálního dotazu.

3. **Zpracování přirozeného jazyka (NLP)**:
   - K porozumění a výkladu dotazů formulovaných v přirozeném jazyce se používají techniky NLP. Patří sem například rozpoznávání entit, analýza sentimentu a parsování dotazů.

4. **Personalizace**:
   - Personalizace výsledků vyhledávání na základě historie, preferencí a zpětné vazby uživatele zvyšuje relevanci načtených informací.

#### Praktický příklad: Vyhledávání podle záměru v cestovní kanceláři

Podívejme se na Travel Agent jako na příklad, na kterém si ukážeme, jak lze implementovat vyhledávání podle záměru.

1. **Shromažďování uživatelských preferencí**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Porozumění záměru uživatele**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Povědomí o kontextu**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Vyhledávání a personalizace výsledků**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Příklad použití**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Generování kódu jako nástroj

Agenti generující kód používají modely AI k psaní a spouštění kódu, řešení složitých problémů a automatizaci úloh.

### Agenti generující kód

Agenti generující kód používají generativní modely AI k psaní a spouštění kódu. Tito agenti dokážou řešit složité problémy, automatizovat úlohy a poskytovat cenné poznatky generováním a spouštěním kódu v různých programovacích jazycích.

#### Praktická použití

1. **Automatické generování kódu**: Generujte úryvky kódu pro konkrétní úlohy, například analýzu dat, procházení webu nebo strojové učení.
2. **SQL jako RAG**: Pomocí dotazů SQL načítejte a upravujte data z databází.
3. **Řešení problémů**: Vytvářejte a spouštějte kód k řešení konkrétních problémů, například k optimalizaci algoritmů nebo analýze dat.

#### Příklad: Agent generující kód pro analýzu dat

Představte si, že navrhujete agenta generujícího kód. Mohl by fungovat například takto:

1. **Úloha**: Analyzovat datovou sadu a identifikovat trendy a vzorce.
2. **Kroky**:
   - Načíst datovou sadu do nástroje pro analýzu dat.
   - Vygenerovat dotazy SQL k filtrování a agregaci dat.
   - Spustit dotazy a načíst výsledky.
   - Pomocí výsledků vytvořit vizualizace a získat poznatky.
3. **Potřebné prostředky**: Přístup k datové sadě, nástroje pro analýzu dat a funkce SQL.
4. **Zkušenosti**: Využívat výsledky předchozích analýz ke zlepšení přesnosti a relevance budoucích analýz.

### Příklad: Agent generující kód pro cestovní kancelář

V tomto příkladu navrhneme agenta generujícího kód, Travel Agent, který bude uživatelům pomáhat s plánováním cest generováním a spouštěním kódu. Tento agent dokáže zpracovávat úlohy, jako je načítání možností cestování, filtrování výsledků a sestavování itineráře s využitím generativní AI.

#### Přehled agenta generujícího kód

1. **Shromažďování uživatelských preferencí**: Získává vstupy od uživatele, například cílovou destinaci, data cesty, rozpočet a zájmy.
2. **Generování kódu pro načtení dat**: Generuje úryvky kódu pro získání údajů o letech, hotelech a atrakcích.
3. **Spouštění vygenerovaného kódu**: Spouští vygenerovaný kód a načítá aktuální informace.
4. **Generování itineráře**: Sestavuje načtená data do personalizovaného cestovního plánu.
5. **Úprava na základě zpětné vazby**: Získává zpětnou vazbu od uživatele a v případě potřeby znovu generuje kód, aby výsledky vylepšil.

#### Implementace krok za krokem

1. **Shromažďování uživatelských preferencí**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generování kódu pro načtení dat**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Spouštění vygenerovaného kódu**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Generování itineráře**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Úprava na základě zpětné vazby**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Využití povědomí o prostředí a uvažování

Znalost schématu tabulky může skutečně zlepšit proces generování dotazů díky využití povědomí o prostředí a uvažování.

Zde je příklad, jak toho lze dosáhnout:

1. **Porozumění schématu**: Systém porozumí schématu tabulky a použije tyto informace jako základ pro generování dotazů.
2. **Úprava na základě zpětné vazby**: Systém upraví uživatelské preference na základě zpětné vazby a vyhodnotí, která pole ve schématu je třeba aktualizovat.
3. **Generování a spouštění dotazů**: Systém vygeneruje a spustí dotazy k načtení aktualizovaných údajů o letech a hotelech na základě nových preferencí.

Zde je aktualizovaný příklad kódu Pythonu, který tyto koncepty zahrnuje:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Vysvětlení – rezervace na základě zpětné vazby

1. **Povědomí o schématu**: Slovník `schema` určuje, jak se mají preference upravit na základě zpětné vazby. Obsahuje pole jako `favorites` a `avoid` s odpovídajícími úpravami.
2. **Úprava preferencí (metoda `adjust_based_on_feedback`)**: Tato metoda upravuje preference na základě zpětné vazby od uživatele a schématu.
3. **Úpravy založené na prostředí (metoda `adjust_based_on_environment`)**: Tato metoda přizpůsobuje úpravy podle schématu a zpětné vazby.
4. **Generování a spouštění dotazů**: Systém vygeneruje kód pro načtení aktualizovaných údajů o letech a hotelech na základě upravených preferencí a simuluje spuštění těchto dotazů.
5. **Generování itineráře**: Systém vytvoří aktualizovaný itinerář na základě nových údajů o letech, hotelech a atrakcích.

Díky tomu, že systém bere v úvahu prostředí a uvažuje na základě schématu, může generovat přesnější a relevantnější dotazy, což vede k lepším doporučením cest a personalizovanějšímu uživatelskému prostředí.

### Použití SQL jako techniky generování rozšířeného o vyhledávání (RAG)

SQL (Structured Query Language) je výkonný nástroj pro práci s databázemi. Pokud se používá jako součást přístupu generování rozšířeného o vyhledávání (RAG), může načítat relevantní data z databází, která slouží jako podklad pro tvorbu odpovědí nebo akcí agentů AI. Podívejme se, jak lze SQL použít jako techniku RAG v kontextu agenta Travel Agent.

#### Klíčové koncepty

1. **Práce s databází**:
   - SQL se používá k dotazování databází, načítání relevantních informací a úpravám dat.
   - Příklad: Načítání podrobností o letech, informací o hotelech a atrakcích z cestovní databáze.

2. **Integrace s RAG**:
   - Dotazy SQL se generují na základě vstupu a preferencí uživatele.
   - Načtená data se pak používají k vytváření personalizovaných doporučení nebo akcí.

3. **Dynamické generování dotazů**:
   - Agent AI generuje dynamické dotazy SQL na základě kontextu a potřeb uživatele.
   - Příklad: Přizpůsobení dotazů SQL k filtrování výsledků podle rozpočtu, dat a zájmů.

#### Použití

- **Automatické generování kódu**: Generování úryvků kódu pro konkrétní úlohy.
- **SQL jako RAG**: Použití dotazů SQL k úpravám dat.
- **Řešení problémů**: Vytváření a spouštění kódu k řešení problémů.

**Příklad**:
Agent pro analýzu dat:

1. **Úloha**: Analyzovat datovou sadu a najít trendy.
2. **Kroky**:
   - Načíst datovou sadu.
   - Vygenerovat dotazy SQL k filtrování dat.
   - Spustit dotazy a načíst výsledky.
   - Vytvořit vizualizace a získat poznatky.
3. **Prostředky**: Přístup k datové sadě, funkce SQL.
4. **Zkušenosti**: Využívat předchozí výsledky ke zlepšení budoucích analýz.

#### Praktický příklad: Použití SQL v agentovi Travel Agent

1. **Shromažďování uživatelských preferencí**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generování dotazů SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Spouštění dotazů SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Generování doporučení**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Příklady dotazů SQL

1. **Dotaz na lety**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Dotaz na hotely**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Dotaz na atrakce**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Díky využití SQL jako součásti techniky generování rozšířeného o vyhledávání (RAG) mohou agenti AI, jako je Travel Agent, dynamicky načítat a používat relevantní data k poskytování přesných a personalizovaných doporučení.

### Příklad metakognice

Abychom předvedli implementaci metakognice, vytvořme jednoduchého agenta, který při řešení problému *reflektuje svůj rozhodovací proces*. V tomto příkladu vytvoříme systém, v němž se agent snaží optimalizovat výběr hotelu, ale následně vyhodnocuje vlastní uvažování a upravuje svou strategii, když udělá chybu nebo zvolí méně vhodnou možnost.

Nasimulujeme to na jednoduchém příkladu, kdy agent vybírá hotely na základě kombinace ceny a kvality, ale své rozhodnutí bude „reflektovat“ a podle toho jej upravovat.

#### Jak to ilustruje metakognici:

1. **Počáteční rozhodnutí**: Agent vybere nejlevnější hotel, aniž by zohlednil vliv kvality.
2. **Reflexe a vyhodnocení**: Po počáteční volbě agent pomocí zpětné vazby od uživatele ověří, zda jde o „špatnou“ volbu. Pokud zjistí, že kvalita hotelu byla příliš nízká, zamyslí se nad svým uvažováním.
3. **Úprava strategie**: Na základě reflexe agent upraví strategii a přejde od volby „nejlevnější“ k „nejvyšší kvalitě“, čímž zlepší svůj rozhodovací proces v dalších iteracích.

Zde je příklad:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Metakognitivní schopnosti agentů

Klíčová je zde schopnost agenta:
- Vyhodnocovat svá předchozí rozhodnutí a rozhodovací proces.
- Upravovat svou strategii na základě této reflexe, tedy uplatňovat metakognici v praxi.

Jde o jednoduchou formu metakognice, při níž je systém schopen upravovat svůj proces uvažování na základě interní zpětné vazby.

### Závěr

Metakognice je mocný nástroj, který může výrazně rozšířit schopnosti agentů AI. Začleněním metakognitivních procesů můžete navrhovat inteligentnější, přizpůsobivější a efektivnější agenty. Pomocí dalších zdrojů můžete dále prozkoumat fascinující svět metakognice u agentů AI.

### Máte další otázky ohledně návrhového vzoru metakognice?

Připojte se k [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na otázky o agentech AI.

## Předchozí lekce

[Návrhový vzor více agentů](../08-multi-agent/README.md)

## Další lekce

[Agenti AI v produkci](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->