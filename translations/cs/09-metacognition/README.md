[![Návrh víceagentního systému](../../../translated_images/cs/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_
# Metakognice v agentech AI

## Úvod

Tento [notebook Pythonu](./code_samples/09-python-agent-framework.ipynb) běží v projektu Foundry po přihlášení pomocí CLI. Postupujte podle pokynů v části [nastavení kurzu](../00-course-setup/README.md#verify-your-setup); klíč API uvedený v samostatném příkladu níže není pro notebook potřeba.

Vítejte v lekci o metakognici v agentech AI! Tato kapitola je určena začátečníkům, které zajímá, jak mohou agenti AI přemýšlet o vlastních myšlenkových procesech. Na konci této lekce budete rozumět základním pojmům a získáte praktické příklady, které můžete využít při návrhu agentů AI s metakognicí.

## Cíle výuky

Po dokončení této lekce budete schopni:

1. Porozumět důsledkům uvažovacích smyček v definicích agentů.
2. Využívat techniky plánování a vyhodnocování k podpoře samoopravných agentů.
3. Vytvářet vlastní agenty schopné upravovat kód za účelem plnění úkolů.

## Úvod do metakognice

Metakognice označuje vyšší kognitivní procesy, které zahrnují přemýšlení o vlastním přemýšlení. U agentů AI to znamená schopnost vyhodnocovat a upravovat své jednání na základě sebeuvědomění a minulých zkušeností. Metakognice neboli „přemýšlení o přemýšlení“ je důležitým pojmem při vývoji agentních systémů AI. Znamená, že si systémy AI uvědomují své vlastní vnitřní procesy a dokážou podle toho sledovat, regulovat a přizpůsobovat své chování. Podobně jako když sami čteme situaci nebo se zamýšlíme nad problémem. Toto sebeuvědomění může systémům AI pomoci lépe se rozhodovat, rozpoznávat chyby a postupem času zlepšovat jejich výkon – opět to souvisí s Turingovým testem a debatou o tom, zda AI převezme vládu.

V kontextu agentních systémů AI může metakognice pomoci řešit několik problémů, například:
- Transparentnost: Zajistit, aby systémy AI dokázaly vysvětlit své uvažování a rozhodnutí.
- Uvažování: Posílit schopnost systémů AI syntetizovat informace a činit správná rozhodnutí.
- Adaptace: Umožnit systémům AI přizpůsobovat se novým prostředím a měnícím se podmínkám.
- Vnímání: Zlepšit přesnost, s jakou systémy AI rozpoznávají a interpretují data ze svého okolí.

### Co je metakognice?

Metakognice neboli „přemýšlení o přemýšlení“ je vyšší kognitivní proces, který zahrnuje sebeuvědomění a seberegulaci vlastních kognitivních procesů. V oblasti AI umožňuje metakognice agentům vyhodnocovat a přizpůsobovat jejich strategie a činnost, což zlepšuje jejich schopnosti řešit problémy a rozhodovat se. Díky porozumění metakognici můžete navrhovat agenty AI, kteří jsou nejen inteligentnější, ale také přizpůsobivější a efektivnější. Při skutečné metakognici byste viděli, jak AI výslovně uvažuje o vlastním uvažování.

Příklad: „Upřednostnil jsem levnější lety, protože… Možná mi unikají přímé lety, tak to znovu prověřím.“.
Sledování toho, jak nebo proč zvolil určitou trasu.
- Uvědomění, že dělal chyby, protože se příliš spoléhal na uživatelské preference z minula, a následná úprava strategie rozhodování, nejen konečného doporučení.
- Rozpoznávání vzorců, například: „Kdykoli uživatel zmíní ‚příliš mnoho lidí‘, neměl bych pouze vyřadit některé atrakce, ale také si uvědomit, že můj způsob výběru ‚nejlepších atrakcí‘ je chybný, pokud je vždy řadím podle popularity.“

### Význam metakognice v agentech AI

Metakognice hraje při návrhu agentů AI zásadní roli z několika důvodů:

![Význam metakognice](../../../translated_images/cs/importance-of-metacognition.b381afe9aae352f7.webp)

- Sebereflexe: Agenti mohou vyhodnocovat vlastní výkon a určovat oblasti, které je třeba zlepšit.
- Přizpůsobivost: Agenti mohou upravovat své strategie na základě minulých zkušeností a měnícího se prostředí.
- Oprava chyb: Agenti mohou samostatně odhalovat a opravovat chyby, což vede k přesnějším výsledkům.
- Správa zdrojů: Agenti mohou plánováním a vyhodnocováním svých činností optimalizovat využití zdrojů, například času a výpočetního výkonu.

## Složky agenta AI

Než se pustíme do metakognitivních procesů, je důležité porozumět základním složkám agenta AI. Agent AI se obvykle skládá z těchto částí:

- Osobnost: Povaha a vlastnosti agenta, které určují, jak komunikuje s uživateli.
- Nástroje: Schopnosti a funkce, které agent může využívat.
- Dovednosti: Znalosti a odborné schopnosti, které agent má.

Tyto složky společně tvoří „odborný celek“ schopný plnit konkrétní úkoly.

**Příklad**:
Představte si cestovní kancelář, jejíž agent nejen plánuje vaši dovolenou, ale také upravuje svůj postup na základě dat v reálném čase a zkušeností z cest zákazníků v minulosti.

### Příklad: Metakognice ve službě cestovního agenta

Představte si, že navrhujete službu cestovního agenta využívající AI. Tento agent s názvem „Travel Agent“ pomáhá uživatelům plánovat dovolenou. Aby byla do služby začleněna metakognice, musí Travel Agent vyhodnocovat a upravovat své jednání na základě sebeuvědomění a minulých zkušeností. Metakognice by se mohla uplatnit takto:

#### Aktuální úkol

Aktuálním úkolem je pomoci uživateli naplánovat cestu do Paříže.

#### Kroky potřebné ke splnění úkolu

1. **Zjištění preferencí uživatele**: Zeptat se uživatele na termín cesty, rozpočet a zájmy (například muzea, kuchyně, nakupování)a případné zvláštní požadavky.
2. **Získání informací**: Vyhledat lety, ubytování, atrakce a restaurace odpovídající preferencím uživatele.
3. **Vytvoření doporučení**: Připravit personalizovaný itinerář s podrobnostmi o letech, rezervacemi hotelu a návrhy aktivit.
4. **Úpravy na základě zpětné vazby**: Požádat uživatele o zpětnou vazbu k doporučením a provést potřebné úpravy.

#### Potřebné zdroje

- Přístup k databázím rezervací letů a hotelů.
- Informace o pařížských atrakcích a restauracích.
- Údaje o zpětné vazbě uživatelů z předchozích interakcí.

#### Zkušenosti a sebereflexe

Travel Agent pomocí metakognice vyhodnocuje svůj výkon a učí se z minulých zkušeností. Například:

1. **Analýza zpětné vazby od uživatelů**: Travel Agent kontroluje zpětnou vazbu od uživatelů, aby zjistil, která doporučení byla přijata kladně a která ne. Podle toho upravuje budoucí návrhy.
2. **Přizpůsobivost**: Pokud uživatel dříve uvedl, že nemá rád přeplněná místa, Travel Agent se v budoucnu vyhne doporučování oblíbených turistických míst v době špičky.
3. **Oprava chyb**: Pokud Travel Agent v minulosti udělal chybu při rezervaci, například doporučil plně obsazený hotel, naučí se před vytvořením doporučení důkladněji ověřovat dostupnost.

#### Praktický příklad pro vývojáře

Zde je zjednodušený příklad toho, jak by mohl vypadat kód Travel Agent se začleněnou metakognicí:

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

#### Proč je metakognice důležitá

- **Sebereflexe**: Agenti mohou analyzovat svůj výkon a určovat oblasti, které je třeba zlepšit.
- **Přizpůsobivost**: Agenti mohou upravovat strategie podle zpětné vazby a měnících se podmínek.
- **Oprava chyb**: Agenti mohou samostatně odhalovat a opravovat chyby.
- **Správa zdrojů**: Agenti mohou optimalizovat využití zdrojů, například času a výpočetního výkonu.

Díky začlenění metakognice může Travel Agent poskytovat personalizovanější a přesnější cestovní doporučení, a zlepšovat tak celkovou uživatelskou zkušenost.

---

## 2. Plánování u agentů

Plánování je zásadní součástí chování agentů AI. Zahrnuje vymezení kroků potřebných k dosažení cíle s ohledem na aktuální stav, zdroje a možné překážky.

### Prvky plánování

- **Aktuální úkol**: Jasně definujte úkol.
- **Kroky potřebné ke splnění úkolu**: Rozdělte úkol na zvládnutelné kroky.
- **Potřebné zdroje**: Určete potřebné zdroje.
- **Zkušenosti**: Při plánování využívejte zkušenosti z minulosti.

**Příklad**:
Zde jsou kroky, které musí Travel Agent provést, aby uživateli účinně pomohl naplánovat cestu:

### Postup pro Travel Agent

1. **Zjištění preferencí uživatele**
   - Zeptat se uživatele na podrobnosti o termínu cesty, rozpočtu, zájmech a případných zvláštních požadavcích.
   - Příklady: „Kdy plánujete cestovat?“ „Jaké je vaše rozmezí rozpočtu?“ „Jaké aktivity si na dovolené užíváte?“

2. **Získání informací**
   - Vyhledat vhodné možnosti cestování podle preferencí uživatele.
   - **Lety**: Vyhledat dostupné lety v rámci rozpočtu uživatele a v jeho preferovaných termínech cesty.
   - **Ubytování**: Najít hotely nebo pronajímané objekty odpovídající preferencím uživatele ohledně polohy, ceny a vybavení.
   - **Atrakce a restaurace**: Najít oblíbené atrakce, aktivity a možnosti stravování odpovídající zájmům uživatele.

3. **Vytvoření doporučení**
   - Sestavit z získaných informací personalizovaný itinerář.
   - Uvést podrobnosti, například možnosti letů, rezervace hotelu a návrhy aktivit, a doporučení přizpůsobit preferencím uživatele.

4. **Předložení itineráře uživateli**
   - Sdílet navržený itinerář s uživatelem ke kontrole.
   - Příklad: „Zde je návrh itineráře pro vaši cestu do Paříže. Obsahuje podrobnosti o letech, rezervace hotelu a seznam doporučených aktivit a restaurací. Dejte mi vědět, co si o tom myslíte!"

5. **Získání zpětné vazby**
   - Požádat uživatele o zpětnou vazbu k navrženému itineráři.
   - Příklady: „Vyhovují vám možnosti letů?“ „Je hotel vhodný pro vaše potřeby?“ „Chtěli byste nějaké aktivity přidat nebo odebrat?“

6. **Úpravy na základě zpětné vazby**
   - Upravit itinerář podle zpětné vazby od uživatele.
   - Provést potřebné změny doporučených letů, ubytování a aktivit, aby lépe odpovídaly preferencím uživatele.

7. **Závěrečné potvrzení**
   - Předložit uživateli aktualizovaný itinerář ke konečnému potvrzení.
   - Příklad: „Provedl jsem úpravy podle vaší zpětné vazby. Zde je aktualizovaný itinerář. Vypadá všechno dobře?“

8. **Rezervace a potvrzení**
   - Jakmile uživatel itinerář schválí, pokračovat rezervací letů, ubytování a případných předem naplánovaných aktivit.
   - Odeslat uživateli podrobnosti potvrzení.

9. **Průběžná podpora**
   - Zůstat k dispozici a pomáhat uživateli se změnami nebo dalšími požadavky před cestou i během ní.
   - Příklad: „Pokud budete během cesty potřebovat další pomoc, neváhejte se na mě kdykoli obrátit!"

### Ukázková interakce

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

Nejprve si vysvětleme rozdíl mezi nástrojem RAG a předběžným načtením kontextu

![RAG versus načítání kontextu](../../../translated_images/cs/rag-vs-context.9eae588520c00921.webp)

### Generování s rozšířeným vyhledáváním (RAG)

RAG kombinuje systém vyhledávání s generativním modelem. Po zadání dotazu vyhledávací systém získá relevantní dokumenty nebo data z externího zdroje a tyto informace se použijí k rozšíření vstupu generativního modelu. Model tak může vytvářet přesnější odpovědi, které lépe odpovídají kontextu.

V systému RAG agent vyhledá relevantní informace ve znalostní bázi a použije je k vytvoření vhodných odpovědí nebo akcí.

### Korektivní přístup RAG

Korektivní přístup RAG se zaměřuje na využití technik RAG k opravě chyb a zvýšení přesnosti agentů AI. Zahrnuje:

1. **Technika tvorby promptů**: Používání konkrétních promptů, které agenta vedou při vyhledávání relevantních informací.
2. **Nástroj**: Implementace algoritmů a mechanismů, které agentovi umožní vyhodnotit relevanci získaných informací a vytvářet přesné odpovědi.
3. **Vyhodnocování**: Průběžné hodnocení výkonu agenta a provádění úprav ke zvýšení jeho přesnosti a efektivity.

#### Příklad: Korektivní RAG ve vyhledávacím agentovi

Představte si vyhledávacího agenta, který získává informace z webu, aby odpovídal na dotazy uživatelů. Korektivní přístup RAG může zahrnovat:

1. **Technika tvorby promptů**: Formulování vyhledávacích dotazů na základě vstupu uživatele.
2. **Nástroj**: Využití algoritmů zpracování přirozeného jazyka a strojového učení k řazení a filtrování výsledků vyhledávání.
3. **Vyhodnocování**: Analýzu zpětné vazby od uživatelů s cílem rozpoznat a opravit nepřesnosti ve vyhledaných informacích.

### Korektivní RAG v Travel Agent

Korektivní RAG (Generování s rozšířeným vyhledáváním) zlepšuje schopnost AI vyhledávat a vytvářet informace a zároveň opravovat případné nepřesnosti. Podívejme se, jak může Travel Agent využít korektivní přístup RAG k poskytování přesnějších a relevantnějších cestovních doporučení.

Zahrnuje to:

- **Technika tvorby promptů:** Používání konkrétních promptů, které agenta vedou při vyhledávání relevantních informací.
- **Nástroj:** Implementace algoritmů a mechanismů, které agentovi umožní vyhodnotit relevanci získaných informací a vytvářet přesné odpovědi.
- **Vyhodnocování:** Průběžné hodnocení výkonu agenta a provádění úprav ke zvýšení jeho přesnosti a efektivity.

#### Postup implementace korektivního RAG v Travel Agent

1. **První interakce s uživatelem**
   - Travel Agent zjistí počáteční preference uživatele, například cílovou destinaci, termín cesty, rozpočet a zájmy.
   - Příklad:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Vyhledání informací**
   - Travel Agent vyhledá informace o letech, ubytování, atrakcích a restauracích podle preferencí uživatele.
   - Příklad:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Vytvoření počátečních doporučení**
   - Travel Agent použije získané informace k vytvoření personalizovaného itineráře.
   - Příklad:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Získání zpětné vazby od uživatele**
   - Travel Agent požádá uživatele o zpětnou vazbu k počátečním doporučením.
   - Příklad:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces korektivního RAG**
   - **Technika tvorby promptů**: Travel Agent na základě zpětné vazby od uživatele vytvoří nové vyhledávací dotazy.
     - Příklad:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Nástroj**: Travel Agent pomocí algoritmů seřadí a vyfiltruje nové výsledky vyhledávání a zdůrazní jejich relevanci podle zpětné vazby od uživatele.
     - Příklad:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vyhodnocování**: Travel Agent průběžně vyhodnocuje relevanci a přesnost svých doporučení analýzou zpětné vazby od uživatele a provádí potřebné úpravy.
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

Zde je zjednodušený příklad kódu v Pythonu, který začleňuje korektivní přístup RAG do Travel Agent:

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

Předběžné načtení kontextu spočívá v načtení relevantního kontextu nebo základních informací do modelu před zpracováním dotazu. Model má tyto informace k dispozici od samého začátku, takže může vytvářet informovanější odpovědi, aniž by během procesu musel načítat další data.

Zde je zjednodušený příklad toho, jak by mohlo vypadat předběžné načtení kontextu pro aplikaci cestovní kanceláře v Pythonu:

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

1. **Inicializace (`__init__` metoda)**: Třída `TravelAgent` předem načte slovník s informacemi o oblíbených destinacích, jako jsou Paříž, Tokio, New York a Sydney. Tento slovník obsahuje údaje, například zemi, měnu, jazyk a hlavní zajímavosti každé destinace.

2. **Načítání informací (`get_destination_info` metoda)**: Když se uživatel zeptá na konkrétní destinaci, `get_destination_info` metoda načte příslušné informace z předem načteného kontextového slovníku.

Díky předběžnému načtení kontextu může aplikace cestovní kanceláře rychle odpovídat na dotazy uživatelů, aniž by musela tyto informace v reálném čase získávat z externího zdroje. Aplikace tak pracuje efektivněji a pohotověji.

### Zahájení plánu s cílem před jeho průběžným upravováním

Zahájení plánu s cílem znamená začít s jasně stanoveným záměrem nebo požadovaným výsledkem. Když model tento cíl předem určí, může se jím v průběhu iterativního procesu řídit. Pomáhá to zajistit, aby každá iterace přibližovala dosažení požadovaného výsledku, a celý proces tak byl efektivnější a cílenější.

Zde je příklad, jak byste mohli před průběžným upravováním zahájit plán cesty s cílem pro cestovní kancelář v Pythonu:

### Scénář

Cestovní kancelář chce klientovi naplánovat dovolenou na míru. Cílem je vytvořit itinerář, který maximalizuje spokojenost klienta s ohledem na jeho preference a rozpočet.

### Postup

1. Určete preference a rozpočet klienta.
2. Na základě těchto preferencí vytvořte výchozí plán.
3. Plán průběžně upravujte a optimalizujte s ohledem na spokojenost klienta.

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

1. **Inicializace (`__init__` metoda)**: Třída `TravelAgent` se inicializuje seznamem možných destinací, z nichž každá má vlastnosti, jako jsou název, cena a typ aktivit.

2. **Zahájení plánu (`bootstrap_plan` metoda)**: Tato metoda vytvoří výchozí plán cesty na základě preferencí a rozpočtu klienta. Prochází seznam destinací a přidává je do plánu, pokud odpovídají preferencím klienta a vejdou se do jeho rozpočtu.

3. **Porovnání preferencí (`match_preferences` metoda)**: Tato metoda ověřuje, zda destinace odpovídá preferencím klienta.

4. **Průběžné upravování plánu (`iterate_plan` metoda)**: Tato metoda vylepšuje výchozí plán tím, že se pokouší nahradit každou destinaci v plánu vhodnější alternativou s ohledem na preference klienta a omezení rozpočtu.

5. **Výpočet nákladů (`calculate_cost` metoda)**: Tato metoda vypočítá celkové náklady aktuálního plánu, včetně případné nové destinace.

#### Příklad použití

- **Výchozí plán**: Cestovní kancelář vytvoří výchozí plán podle klientových preferencí, které zahrnují prohlídky památek, a rozpočtu ve výši $2000.
- **Upravený plán**: Cestovní kancelář plán průběžně upravuje a optimalizuje s ohledem na preference klienta a jeho rozpočet.

Když se plán zahájí s jasným cílem (například maximalizovat spokojenost klienta) a průběžně se upravuje, může cestovní kancelář vytvořit itinerář na míru, který je zároveň optimalizovaný. Tento přístup zajišťuje, že plán cesty od začátku odpovídá preferencím a rozpočtu klienta a s každou další iterací se zlepšuje.

### Využití LLM k přeuspořádání pořadí a hodnocení

Velké jazykové modely (LLM) lze využít k přeuspořádání pořadí a hodnocení tím, že posuzují relevanci a kvalitu načtených dokumentů nebo vygenerovaných odpovědí. Funguje to takto:

**Načtení:** Počáteční krok načtení získá na základě dotazu sadu kandidátních dokumentů nebo odpovědí.

**Přeuspořádání pořadí:** LLM vyhodnotí tyto kandidáty a změní jejich pořadí podle relevance a kvality. Díky tomu se nejrelevantnější a nejkvalitnější informace zobrazí jako první.

**Hodnocení:** LLM přiřadí každému kandidátovi skóre vyjadřující jeho relevanci a kvalitu. To pomáhá vybrat pro uživatele nejlepší odpověď nebo dokument.

Využitím LLM k přeuspořádání pořadí a hodnocení může systém poskytovat přesnější informace, které lépe odpovídají kontextu, a zlepšit tak celkovou uživatelskou zkušenost.

Zde je příklad, jak může cestovní kancelář využít velký jazykový model (LLM) k přeuspořádání pořadí a hodnocení destinací podle preferencí uživatele v Pythonu:

#### Scénář – Cestování podle preferencí

Cestovní kancelář chce klientovi doporučit nejlepší destinace podle jeho preferencí. LLM pomůže změnit pořadí destinací a ohodnotit je, aby se zobrazily nejrelevantnější možnosti.

#### Postup:

1. Získejte preference uživatele.
2. Načtěte seznam možných destinací.
3. Pomocí LLM změňte pořadí destinací a ohodnoťte je podle preferencí uživatele.

Zde je návod, jak můžete předchozí příklad upravit pro použití Azure OpenAI Services:

#### Požadavky

1. Potřebujete předplatné Azure.
2. Vytvořte prostředek Azure OpenAI a získejte klíč API.

#### Příklad kódu v Pythonu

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

1. **Inicializace**: Třída `TravelAgent` se inicializuje seznamem možných destinací, z nichž každá má vlastnosti, jako jsou název a popis.

2. **Získávání doporučení (`get_recommendations` metoda)**: Tato metoda vytvoří na základě preferencí uživatele výzvu pro službu Azure OpenAI a odešle požadavek HTTP POST na rozhraní Azure OpenAI API, aby získala destinace s novým pořadím a přiřazeným skóre.

3. **Generování výzvy (`generate_prompt` metoda)**: Tato metoda sestaví výzvu pro Azure OpenAI, která obsahuje preference uživatele a seznam destinací. Výzva modelu zadává, aby změnil pořadí destinací a ohodnotil je podle zadaných preferencí.

4. **Volání API**: Knihovna `requests` se používá k odeslání požadavku HTTP POST na koncový bod Azure OpenAI API. Odpověď obsahuje destinace s novým pořadím a přiřazeným skóre.

5. **Příklad použití**: Cestovní kancelář shromáždí preference uživatele (například zájem o prohlídky památek a různorodou kulturu) a pomocí služby Azure OpenAI získá doporučení destinací s novým pořadím a přiřazeným skóre.

Nezapomeňte nahradit `your_azure_openai_api_key` skutečným klíčem API Azure OpenAI a `https://your-endpoint.com/...` skutečnou adresou URL koncového bodu vašeho nasazení Azure OpenAI.

Využitím LLM k přeuspořádání pořadí a hodnocení může cestovní kancelář klientům poskytovat personalizovanější a relevantnější doporučení cest, a zlepšit tak jejich celkovou zkušenost.

### RAG: technika zadávání výzev versus nástroj

Generování rozšířené o načítání (RAG) může při vývoji agentů umělé inteligence fungovat jako technika zadávání výzev i jako nástroj. Pochopení rozdílu mezi těmito dvěma způsoby vám může pomoci využívat RAG ve svých projektech efektivněji.

#### RAG jako technika zadávání výzev

**Co to je?**

- Jako technika zadávání výzev zahrnuje RAG formulování konkrétních dotazů nebo výzev, které vedou načítání relevantních informací z rozsáhlého korpusu nebo databáze. Tyto informace se poté použijí k vytvoření odpovědí nebo akcí.

**Jak to funguje:**

1. **Formulování výzev**: Vytvořte dobře strukturované výzvy nebo dotazy podle daného úkolu či vstupu uživatele.
2. **Načítání informací**: Pomocí výzev vyhledejte relevantní data v existující znalostní bázi nebo datové sadě.
3. **Generování odpovědi**: Spojte načtené informace s generativními modely umělé inteligence a vytvořte ucelenou a srozumitelnou odpověď.

**Příklad z cestovní kanceláře**:

- Vstup uživatele: „Chci navštívit muzea v Paříži.“
- Výzva: „Najdi nejlepší muzea v Paříži.“
- Načtené informace: Podrobnosti o muzeu Louvre, Musée d'Orsay atd.
- Vygenerovaná odpověď: „Zde jsou některá z nejlepších muzeí v Paříži: muzeum Louvre, Musée d'Orsay a Centre Pompidou.“

#### RAG jako nástroj

**Co to je?**

- Jako nástroj je RAG integrovaný systém, který automatizuje proces načítání informací a generování odpovědí. Vývojářům tak usnadňuje implementaci komplexních funkcí umělé inteligence, aniž by museli ručně vytvářet výzvy pro každý dotaz.

**Jak to funguje:**

1. **Integrace**: Začleňte RAG do architektury agenta umělé inteligence, aby mohl automaticky zajišťovat načítání informací a generování odpovědí.
2. **Automatizace**: Nástroj zajišťuje celý proces od přijetí vstupu uživatele až po vytvoření konečné odpovědi, aniž by pro jednotlivé kroky potřeboval explicitní výzvy.
3. **Efektivita**: Zvyšuje výkon agenta zjednodušením procesu načítání informací a generování odpovědí, díky čemuž jsou odpovědi rychlejší a přesnější.

**Příklad z cestovní kanceláře**:

- Vstup uživatele: „Chci navštívit muzea v Paříži.“
- Nástroj RAG: Automaticky načte informace o muzeích a vygeneruje odpověď.
- Vygenerovaná odpověď: „Zde jsou některá z nejlepších muzeí v Paříži: muzeum Louvre, Musée d'Orsay a Centre Pompidou.“

### Srovnání

| Aspekt                 | Technika zadávání výzev                                        | Nástroj                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ruční vs. automatické**| Ruční formulování výzev pro každý dotaz.               | Automatizovaný proces načítání informací a generování odpovědí.       |
| **Kontrola**            | Poskytuje větší kontrolu nad procesem načítání informací.             | Zjednodušuje a automatizuje načítání informací i generování odpovědí.|
| **Flexibilita**        | Umožňuje přizpůsobit výzvy konkrétním potřebám.      | Efektivnější pro rozsáhlá nasazení.       |
| **Složitost**         | Vyžaduje tvorbu a dolaďování výzev.                  | Snadnější integrace do architektury agenta umělé inteligence. |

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

Vyhodnocování relevance je zásadním aspektem výkonu agenta umělé inteligence. Zajišťuje, že informace, které agent načte a vygeneruje, jsou pro uživatele vhodné, přesné a užitečné. Podívejme se, jak vyhodnocovat relevanci u agentů umělé inteligence, včetně praktických příkladů a technik.

#### Klíčové pojmy při vyhodnocování relevance

1. **Povědomí o kontextu**:
   - Agent musí rozumět kontextu dotazu uživatele, aby mohl načíst a vytvořit relevantní informace.
   - Příklad: Pokud uživatel požádá o „nejlepší restaurace v Paříži“, agent by měl zohlednit jeho preference, například typ kuchyně a rozpočet.

2. **Přesnost**:
   - Informace poskytované agentem by měly být fakticky správné a aktuální.
   - Příklad: Doporučení právě otevřených restaurací s dobrými recenzemi namísto zastaralých nebo zavřených podniků.

3. **Záměr uživatele**:
   - Agent by měl odvodit záměr uživatele skrytý za dotazem, aby mohl poskytnout co nejrelevantnější informace.
   - Příklad: Pokud uživatel požádá o „cenově dostupné hotely“, agent by měl upřednostnit levné možnosti.

4. **Zpětná vazba**:
   - Průběžné shromažďování a analýza zpětné vazby od uživatelů agentovi pomáhají zdokonalovat proces vyhodnocování relevance.
   - Příklad: Zohlednění hodnocení a zpětné vazby uživatelů k předchozím doporučením pomáhá zlepšovat budoucí odpovědi.

#### Praktické techniky vyhodnocování relevance

1. **Bodování relevance**:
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
   - Odstraňte nerelevantní položky a zbývající seřaďte podle skóre relevance.
   - Příklad:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Zpracování přirozeného jazyka (NLP)**:
   - K porozumění dotazu uživatele a načtení relevantních informací použijte techniky NLP.
   - Příklad:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Začlenění zpětné vazby od uživatelů**:
   - Shromažďujte zpětnou vazbu uživatelů k poskytnutým doporučením a využijte ji k úpravě budoucího vyhodnocování relevance.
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

Zde je praktický příklad, jak může Travel Agent vyhodnocovat relevanci doporučení cest:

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

Vyhledávání podle záměru zahrnuje pochopení a interpretaci skrytého účelu nebo cíle uživatelova dotazu, aby bylo možné načíst a vytvořit co nejrelevantnější a nejužitečnější informace. Tento přístup jde dál než pouhé porovnávání klíčových slov a zaměřuje se na skutečné potřeby a kontext uživatele.

#### Klíčové pojmy při vyhledávání podle záměru

1. **Porozumění záměru uživatele**:
   - Záměr uživatele lze rozdělit do tří hlavních kategorií: informační, navigační a transakční.
     - **Informační záměr**: Uživatel hledá informace o určitém tématu (například „Která muzea v Paříži jsou nejlepší?“).
     - **Navigační záměr**: Uživatel se chce dostat na konkrétní web nebo stránku (například „Oficiální web muzea Louvre“).
     - **Transakční záměr**: Uživatel chce provést transakci, například rezervovat let nebo uskutečnit nákup (například „Rezervovat let do Paříže“).

2. **Povědomí o kontextu**:
   - Analýza kontextu dotazu uživatele pomáhá přesně určit jeho záměr. Patří sem zohlednění předchozích interakcí, preferencí uživatele a konkrétních podrobností aktuálního dotazu.

3. **Zpracování přirozeného jazyka (NLP)**:
   - K pochopení a interpretaci dotazů uživatelů v přirozeném jazyce se používají techniky NLP. Patří sem úlohy, jako je rozpoznávání entit, analýza sentimentu a parsování dotazů.

4. **Personalizace**:
   - Personalizace výsledků vyhledávání podle historie, preferencí a zpětné vazby uživatele zvyšuje relevanci načtených informací.

#### Praktický příklad: Vyhledávání podle záměru v cestovní kanceláři

Uveďme si Travel Agent jako příklad a podívejme se, jak lze vyhledávání podle záměru implementovat.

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

Agenti generující kód využívají modely AI k psaní a spouštění kódu, řešení složitých problémů a automatizaci úloh.

### Agenti generující kód

Agenti generující kód využívají generativní modely AI k psaní a spouštění kódu. Mohou řešit složité problémy, automatizovat úlohy a poskytovat cenné poznatky generováním a spouštěním kódu v různých programovacích jazycích.

#### Praktické aplikace

1. **Automatické generování kódu**: Generujte úryvky kódu pro konkrétní úlohy, například analýzu dat, stahování dat z webu nebo strojové učení.
2. **SQL jako RAG**: Pomocí dotazů SQL načítejte a upravujte data z databází.
3. **Řešení problémů**: Vytvářejte a spouštějte kód k řešení konkrétních problémů, například k optimalizaci algoritmů nebo analýze dat.

#### Příklad: Agent generující kód pro analýzu dat

Představte si, že navrhujete agenta generujícího kód. Mohl by fungovat takto:

1. **Úloha**: Analyzovat datovou sadu a identifikovat trendy a vzorce.
2. **Postup**:
   - Načíst datovou sadu do nástroje pro analýzu dat.
   - Vytvořit dotazy SQL pro filtrování a agregaci dat.
   - Spustit dotazy a načíst výsledky.
   - Použít výsledky k vytvoření vizualizací a získání poznatků.
3. **Potřebné zdroje**: Přístup k datové sadě, nástroje pro analýzu dat a podpora SQL.
4. **Zkušenosti**: Využít výsledky předchozích analýz ke zvýšení přesnosti a relevance budoucích analýz.

### Příklad: Agent generující kód pro cestovní kancelář

V tomto příkladu navrhneme agenta generujícího kód, Travel Agent, který bude uživatelům pomáhat s plánováním cest generováním a spouštěním kódu. Tento agent zvládne úlohy, jako je vyhledávání možností cestování, filtrování výsledků a sestavování itineráře pomocí generativní AI.

#### Přehled agenta generujícího kód

1. **Shromažďování uživatelských preferencí**: Shromažďuje vstupy od uživatele, například cílovou destinaci, termín cesty, rozpočet a zájmy.
2. **Generování kódu pro načítání dat**: Generuje úryvky kódu pro načítání údajů o letech, hotelech a turistických atrakcích.
3. **Spouštění vygenerovaného kódu**: Spouští vygenerovaný kód a načítá aktuální informace.
4. **Sestavení itineráře**: Shromážděné údaje sestaví do personalizovaného cestovního plánu.
5. **Úpravy na základě zpětné vazby**: Získává zpětnou vazbu od uživatele a v případě potřeby znovu generuje kód, aby výsledky vylepšil.

#### Postup implementace

1. **Shromažďování uživatelských preferencí**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generování kódu pro načítání dat**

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

4. **Sestavení itineráře**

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

5. **Úpravy na základě zpětné vazby**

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

Proces generování dotazů lze výrazně vylepšit využitím schématu tabulky, povědomí o prostředí a uvažování.

Zde je příklad, jak toho lze dosáhnout:

1. **Porozumění schématu**: Systém porozumí schématu tabulky a využije tyto informace jako základ pro generování dotazů.
2. **Úpravy na základě zpětné vazby**: Systém upraví uživatelské preference na základě zpětné vazby a vyhodnotí, která pole ve schématu je třeba aktualizovat.
3. **Generování a spouštění dotazů**: Systém vygeneruje a spustí dotazy, aby na základě nových preferencí načetl aktualizované údaje o letech a hotelech.

Zde je aktualizovaný příklad kódu v Pythonu, který tyto koncepty zahrnuje:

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

1. **Znalost schématu**: Slovník `schema` určuje, jak se mají upravovat preference na základě zpětné vazby. Obsahuje pole jako `favorites` a `avoid`, s odpovídajícími úpravami.
2. **Úprava preferencí (`adjust_based_on_feedback` metoda)**: Tato metoda upravuje preference na základě zpětné vazby od uživatele a schématu.
3. **Úpravy na základě prostředí (`adjust_based_on_environment` metoda)**: Tato metoda přizpůsobuje úpravy schématu a zpětné vazbě.
4. **Generování a spouštění dotazů**: Systém vygeneruje kód pro načtení aktualizovaných údajů o letech a hotelech na základě upravených preferencí a simuluje spuštění těchto dotazů.
5. **Sestavení itineráře**: Systém vytvoří aktualizovaný itinerář na základě nových údajů o letech, hotelech a turistických atrakcích.

Díky tomu, že systém vnímá prostředí a uvažuje na základě schématu, dokáže generovat přesnější a relevantnější dotazy, což vede k lepším cestovním doporučením a personalizovanějšímu uživatelskému prostředí.

### Použití SQL jako techniky generování rozšířeného o vyhledávání (RAG) Technika

SQL (strukturovaný dotazovací jazyk) je účinný nástroj pro práci s databázemi. Používá-li se jako součást generování rozšířeného o vyhledávání (RAG) umožňuje SQL načítat relevantní data z databází a využívat je při vytváření odpovědí nebo akcí agentů AI. Podívejme se, jak lze SQL využít jako techniku RAG v kontextu agenta Travel Agent.

#### Klíčové koncepty

1. **Práce s databází**:
   - SQL slouží k dotazování databází, načítání relevantních informací a úpravám dat.
   - Příklad: Načítání údajů o letech, hotelích a turistických atrakcích z cestovní databáze.

2. **Integrace s RAG**:
   - Dotazy SQL se generují na základě vstupu a preferencí uživatele.
   - Načtená data se poté použijí k vytváření personalizovaných doporučení nebo akcí.

3. **Dynamické generování dotazů**:
   - Agent AI generuje dynamické dotazy SQL na základě kontextu a potřeb uživatele.
   - Příklad: Přizpůsobení dotazů SQL k filtrování výsledků podle rozpočtu, termínu a zájmů.

#### Aplikace

- **Automatické generování kódu**: Generování úryvků kódu pro konkrétní úlohy.
- **SQL jako RAG**: Použití dotazů SQL k úpravě dat.
- **Řešení problémů**: Vytváření a spouštění kódu pro řešení problémů.

**Příklad**:
Agent pro analýzu dat:

1. **Úloha**: Analyzovat datovou sadu a najít trendy.
2. **Postup**:
   - Načíst datovou sadu.
   - Vygenerovat dotazy SQL pro filtrování dat.
   - Spustit dotazy a načíst výsledky.
   - Vytvořit vizualizace a získat poznatky.
3. **Zdroje**: Přístup k datové sadě, podpora SQL.
4. **Zkušenosti**: Využít předchozí výsledky ke zlepšení budoucích analýz.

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

3. **Dotaz na turistické atrakce**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Využitím SQL jako součásti generování rozšířeného o vyhledávání (RAG) mohou agenti AI, jako je Travel Agent, dynamicky načítat a využívat relevantní data a poskytovat tak přesná a personalizovaná doporučení.

### Příklad metakognice

Pro ukázku implementace metakognice vytvořme jednoduchého agenta, který *se zamýšlí nad svým rozhodovacím procesem* při řešení problému. V tomto příkladu vytvoříme systém, v němž se agent pokouší vybrat optimální hotel a následně vyhodnotí své vlastní uvažování a upraví strategii, když udělá chybu nebo zvolí neoptimální možnost.

Nasimulujeme to na jednoduchém příkladu, kde agent vybírá hotely na základě kombinace ceny a kvality, ale svá rozhodnutí „reflektuje“ a podle toho upravuje svůj postup.

#### Jak tento příklad ilustruje metakognici:

1. **Počáteční rozhodnutí**: Agent vybere nejlevnější hotel, aniž by zohlednil dopad na kvalitu.
2. **Reflexe a vyhodnocení**: Po prvotním výběru agent pomocí zpětné vazby od uživatele ověří, zda je hotel „špatnou“ volbou. Pokud zjistí, že jeho kvalita byla příliš nízká, zamyslí se nad svým uvažováním.
3. **Úprava strategie**: Agent na základě této reflexe upraví strategii a přejde od volby „nejlevnější“ k volbě „highest_qualityhighest_quality", čímž zlepší rozhodovací proces v dalších opakováních.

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
- Upravovat strategii na základě této reflexe, tedy uplatňovat metakognici v praxi.

Jde o jednoduchou formu metakognice, při níž je systém schopen upravit svůj proces uvažování na základě vnitřní zpětné vazby.

### Závěr

Metakognice je mocný nástroj, který může výrazně rozšířit schopnosti agentů AI. Začleněním metakognitivních procesů můžete navrhovat inteligentnější, přizpůsobivější a efektivnější agenty. Další informace o fascinujícím světě metakognice v agentech AI najdete v doplňkových zdrojích.

### Máte další otázky k návrhovému vzoru metakognice?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky týkající se agentů AI.

## Předchozí lekce

[Návrhový vzor více agentů](../08-multi-agent/README.md)

## Další lekce

[Agenti AI v produkci](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->