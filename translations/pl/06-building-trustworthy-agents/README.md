[![Godne zaufania agenty AI](../../../translated_images/pl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie wideo tej lekcji)_

# Tworzenie godnych zaufania agentów AI

## Wprowadzenie

Ta lekcja obejmuje:

- Jak tworzyć i wdrażać bezpieczne i skuteczne agenty AI
- Ważne kwestie bezpieczeństwa podczas tworzenia agentów AI.
- Jak chronić prywatność danych i użytkowników podczas tworzenia agentów AI.

## Cele nauki

Po ukończeniu tej lekcji dowiesz się, jak:

- Identyfikować zagrożenia i ograniczać ryzyko podczas tworzenia agentów AI.
- Wdrażać środki bezpieczeństwa, aby zapewnić właściwe zarządzanie danymi i dostępem.
- Tworzyć agenty AI, które chronią prywatność danych i zapewniają wysoką jakość obsługi użytkowników.

## Bezpieczeństwo

Najpierw przyjrzyjmy się tworzeniu bezpiecznych aplikacji agentowych. Bezpieczeństwo oznacza, że agent AI działa zgodnie z założeniami. Jako twórcy aplikacji agentowych dysponujemy metodami i narzędziami, które pozwalają zmaksymalizować bezpieczeństwo:

### Tworzenie struktury komunikatów systemowych

Jeśli kiedykolwiek tworzono aplikację AI z wykorzystaniem dużych modeli językowych (LLM), wiadomo, jak ważne jest zaprojektowanie solidnego promptu systemowego lub komunikatu systemowego. Te prompty określają meta-zasady, instrukcje i wytyczne dotyczące sposobu interakcji LLM z użytkownikiem i danymi.

W przypadku agentów AI prompt systemowy jest jeszcze ważniejszy, ponieważ agenty AI potrzebują bardzo szczegółowych instrukcji, aby wykonywać zaprojektowane dla nich zadania.

Aby tworzyć skalowalne prompty systemowe, możemy użyć struktury komunikatu systemowego do zbudowania jednego lub większej liczby agentów w naszej aplikacji:

![Tworzenie struktury komunikatów systemowych](../../../translated_images/pl/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1: Utwórz meta-komunikat systemowy

Meta-prompt zostanie wykorzystany przez LLM do wygenerowania promptów systemowych dla tworzonych przez nas agentów. Projektujemy go jako szablon, aby w razie potrzeby móc efektywnie tworzyć wielu agentów.

Oto przykład meta-komunikatu systemowego, który przekazalibyśmy LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2: Utwórz podstawowy prompt

Następnym krokiem jest utworzenie podstawowego promptu opisującego agenta AI. Należy uwzględnić rolę agenta, zadania, które będzie wykonywać, oraz wszelkie inne obowiązki agenta.

Oto przykład:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3: Przekaż LLM podstawowy komunikat systemowy

Teraz możemy zoptymalizować ten komunikat systemowy, przekazując meta-komunikat systemowy jako komunikat systemowy oraz nasz podstawowy komunikat systemowy.

W rezultacie otrzymamy komunikat systemowy lepiej zaprojektowany do kierowania naszymi agentami AI:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Krok 4: Iteruj i ulepszaj

Zaletą tej struktury komunikatów systemowych jest możliwość łatwiejszego skalowania tworzenia komunikatów systemowych dla wielu agentów, a także ulepszania ich z czasem. Rzadko zdarza się, aby komunikat systemowy działał za pierwszym razem w całym przypadku użycia. Możliwość wprowadzania drobnych zmian i ulepszeń poprzez modyfikowanie podstawowego komunikatu systemowego i przepuszczanie go przez system pozwala porównywać i oceniać wyniki.

## Zrozumienie zagrożeń

Aby tworzyć godne zaufania agenty AI, należy rozumieć zagrożenia i ryzyko dotyczące agentów AI oraz umieć im przeciwdziałać. Przyjrzyjmy się tylko niektórym różnym zagrożeniom dla agentów AI oraz temu, jak można lepiej zaplanować i przygotować się na ich wystąpienie.

![Zrozumienie zagrożeń](../../../translated_images/pl/understanding-threats.89edeada8a97fc0f.webp)

### Zadania i instrukcje

**Opis:** Atakujący próbują zmienić instrukcje lub cele agenta AI za pomocą promptów lub manipulując danymi wejściowymi.

**Ograniczanie ryzyka**: Wykonuj kontrole walidacyjne i stosuj filtry danych wejściowych, aby wykrywać potencjalnie niebezpieczne prompty przed ich przetworzeniem przez agenta AI. Ponieważ takie ataki zazwyczaj wymagają częstych interakcji z agentem, ograniczenie liczby tur w rozmowie to kolejny sposób zapobiegania tego typu atakom.

### Dostęp do systemów krytycznych

**Opis**: Jeśli agent AI ma dostęp do systemów i usług przechowujących poufne dane, atakujący mogą przejąć komunikację między agentem a tymi usługami. Mogą to być bezpośrednie ataki lub pośrednie próby uzyskania informacji o tych systemach za pośrednictwem agenta.

**Ograniczanie ryzyka**: Agenty AI powinny mieć dostęp do systemów wyłącznie wtedy, gdy jest to niezbędne, aby zapobiegać tego typu atakom. Komunikacja między agentem a systemem również powinna być bezpieczna. Wdrożenie uwierzytelniania i kontroli dostępu to kolejny sposób ochrony tych informacji.

### Przeciążenie zasobów i usług

**Opis:** Agenty AI mogą korzystać z różnych narzędzi i usług, aby wykonywać zadania. Atakujący mogą wykorzystać tę możliwość do zaatakowania tych usług, wysyłając dużą liczbę żądań za pośrednictwem agenta AI, co może doprowadzić do awarii systemu lub wysokich kosztów.

**Ograniczanie ryzyka:** Wdróż zasady ograniczające liczbę żądań, które agent AI może wysyłać do usługi. Ograniczenie liczby tur rozmowy i żądań wysyłanych do agenta AI to kolejny sposób zapobiegania tego typu atakom.

### Zatruwanie bazy wiedzy

**Opis:** Ten typ ataku nie jest wymierzony bezpośrednio w agenta AI, lecz w bazę wiedzy i inne usługi, z których agent AI będzie korzystać. Może polegać na uszkodzeniu danych lub informacji, których agent AI użyje do wykonania zadania, co prowadzi do stronniczych lub niezamierzonych odpowiedzi dla użytkownika.

**Ograniczanie ryzyka:** Regularnie weryfikuj dane, z których agent AI będzie korzystać w swoich przepływach pracy. Zadbaj o bezpieczny dostęp do tych danych i upewnij się, że zmieniają je wyłącznie zaufane osoby, aby uniknąć tego typu ataku.

### Błędy kaskadowe

**Opis:** Agenty AI korzystają z różnych narzędzi i usług, aby wykonywać zadania. Błędy spowodowane przez atakujących mogą prowadzić do awarii innych systemów, z którymi połączony jest agent AI, powodując rozszerzenie ataku i utrudniając diagnozowanie problemów.

**Ograniczanie ryzyka**: Jednym ze sposobów uniknięcia takiej sytuacji jest uruchamianie agenta AI w ograniczonym środowisku, na przykład wykonywanie zadań w kontenerze Docker, aby zapobiec bezpośrednim atakom na system. Innym sposobem zapobiegania poważniejszym awariom systemu jest tworzenie mechanizmów awaryjnych i logiki ponawiania prób, gdy określone systemy zwracają błąd.

## Człowiek w pętli

Innym skutecznym sposobem tworzenia godnych zaufania systemów agentów AI jest zastosowanie człowieka w pętli. Tworzy to przepływ, w którym użytkownicy mogą przekazywać agentom opinie w trakcie działania. Użytkownicy działają w zasadzie jak agenci w systemie wieloagentowym, zatwierdzając lub przerywając trwający proces.

![Człowiek w pętli](../../../translated_images/pl/human-in-the-loop.5f0068a678f62f4f.webp)

Oto fragment kodu pokazujący, jak ta koncepcja została zaimplementowana z użyciem platformy Microsoft Agent Framework:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Podsumowanie

Tworzenie godnych zaufania agentów AI wymaga starannego projektowania, solidnych środków bezpieczeństwa i ciągłego doskonalenia. Wdrażając ustrukturyzowane systemy meta-promptów, rozumiejąc potencjalne zagrożenia i stosując strategie ograniczania ryzyka, deweloperzy mogą tworzyć agenty AI, które są zarówno bezpieczne, jak i skuteczne. Ponadto podejście uwzględniające człowieka w pętli pomaga zapewnić, że agenty AI pozostają zgodne z potrzebami użytkowników, a jednocześnie ogranicza ryzyko. Wraz z dalszym rozwojem AI proaktywne podejście do bezpieczeństwa, prywatności i kwestii etycznych będzie kluczowe dla budowania zaufania do systemów opartych na AI i zapewnienia ich niezawodności.

## Przykłady kodu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Instruktaż krok po kroku dotyczący struktury systemu meta-promptów i komunikatów systemowych.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Mechanizmy zatwierdzania przed wykonaniem działania, klasyfikacja poziomów ryzyka i rejestrowanie audytowe dla godnych zaufania agentów.

### Masz więcej pytań dotyczących tworzenia godnych zaufania agentów AI?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby spotkać innych uczących się, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpowiedzialna AI dla Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Ewaluacja i obserwowalność w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Komunikaty systemowe dotyczące bezpieczeństwa</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Szablon oceny ryzyka</a>

## Poprzednia lekcja

[Agentic RAG](../05-agentic-rag/README.md)

## Następna lekcja

[Wzorzec projektowy planowania](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->