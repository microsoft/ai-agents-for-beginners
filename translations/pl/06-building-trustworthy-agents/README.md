[![Godni zaufania agenci AI](../../../translated_images/pl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie z tej lekcji)_

# Tworzenie godnych zaufania agentów AI

## Wprowadzenie

W tej lekcji omówimy:

- Jak tworzyć i wdrażać bezpiecznych i skutecznych agentów AI
- Ważne kwestie bezpieczeństwa, które należy uwzględnić podczas tworzenia agentów AI.
- Jak chronić dane i prywatność użytkowników podczas tworzenia agentów AI.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Rozpoznawać zagrożenia i ograniczać ryzyko podczas tworzenia agentów AI.
- Wdrażać środki bezpieczeństwa zapewniające właściwe zarządzanie danymi i dostępem.
- Tworzyć agentów AI, którzy chronią prywatność danych i zapewniają wysoką jakość obsługi użytkowników.

## Bezpieczeństwo

Najpierw przyjrzyjmy się tworzeniu bezpiecznych aplikacji agentowych. Bezpieczeństwo oznacza, że agent AI działa zgodnie z założeniami. Jako twórcy aplikacji agentowych możemy korzystać z metod i narzędzi, które maksymalizują bezpieczeństwo:

### Tworzenie struktury komunikatu systemowego

Jeśli kiedykolwiek tworzyłeś aplikację AI z użyciem dużych modeli językowych (LLM), wiesz, jak ważne jest zaprojektowanie solidnego promptu systemowego lub komunikatu systemowego. Te prompty określają nadrzędne zasady, instrukcje i wytyczne dotyczące sposobu, w jaki LLM będzie wchodzić w interakcje z użytkownikiem i danymi.

W przypadku agentów AI prompt systemowy jest jeszcze ważniejszy, ponieważ agenci AI będą potrzebować bardzo szczegółowych instrukcji, aby wykonać zaprojektowane dla nich zadania.

Aby tworzyć skalowalne prompty systemowe, możemy użyć struktury komunikatu systemowego do budowania jednego lub wielu agentów w naszej aplikacji:

![Tworzenie struktury komunikatu systemowego](../../../translated_images/pl/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1. Utwórz metakomunikat systemowy 

Meta-prompt będzie używany przez LLM do generowania promptów systemowych dla tworzonych przez nas agentów. Projektujemy go jako szablon, aby w razie potrzeby sprawnie tworzyć wielu agentów.

Oto przykład metakomunikatu systemowego, który przekazalibyśmy LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2. Utwórz podstawowy prompt

Następnym krokiem jest utworzenie podstawowego promptu opisującego agenta AI. Należy określić rolę agenta, zadania, które będzie wykonywać, oraz wszelkie inne jego obowiązki.

Oto przykład:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3. Przekaż LLM podstawowy komunikat systemowy

Teraz możemy zoptymalizować ten komunikat systemowy, przekazując metakomunikat systemowy jako komunikat systemowy oraz nasz podstawowy komunikat systemowy.

W ten sposób otrzymamy komunikat systemowy lepiej dostosowany do kierowania działaniem naszych agentów AI:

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

#### Krok 4. Iteruj i ulepszaj

Zaletą tej struktury komunikatu systemowego jest to, że ułatwia skalowanie tworzenia komunikatów systemowych dla wielu agentów, a także ich ulepszanie z czasem. Rzadko zdarza się, by komunikat systemowy działał zgodnie z oczekiwaniami dla całego przypadku użycia już za pierwszym razem. Możliwość wprowadzania drobnych zmian i ulepszeń w podstawowym komunikacie systemowym, a następnie ponownego przepuszczania go przez system, pozwala porównywać i oceniać wyniki.

## Poznawanie zagrożeń

Aby tworzyć godnych zaufania agentów AI, ważne jest rozumienie zagrożeń i ryzyka dotyczących agenta oraz ograniczanie ich. Przyjrzyjmy się niektórym zagrożeniom dotyczącym agentów AI i sposobom lepszego planowania oraz przygotowania się na nie.

![Poznawanie zagrożeń](../../../translated_images/pl/understanding-threats.89edeada8a97fc0f.webp)

### Zadanie i instrukcje

**Opis:** Atakujący próbują zmienić instrukcje lub cele agenta AI za pomocą promptów albo manipulując danymi wejściowymi.

**Środki zaradcze**: Przeprowadzaj kontrole walidacyjne i stosuj filtry danych wejściowych, aby wykrywać potencjalnie niebezpieczne prompty, zanim zostaną przetworzone przez agenta AI. Ponieważ takie ataki zwykle wymagają częstej interakcji z agentem, innym sposobem zapobiegania im jest ograniczenie liczby tur rozmowy.

### Dostęp do krytycznych systemów

**Opis**: Jeśli agent AI ma dostęp do systemów i usług przechowujących poufne dane, atakujący mogą przejąć komunikację między agentem a tymi usługami. Mogą to być ataki bezpośrednie lub pośrednie próby uzyskania za pośrednictwem agenta informacji o tych systemach.

**Środki zaradcze**: Aby zapobiec tego rodzaju atakom, agenci AI powinni mieć dostęp do systemów wyłącznie w zakresie niezbędnym do wykonywania swoich zadań. Komunikacja między agentem a systemem również powinna być bezpieczna. Wdrożenie uwierzytelniania i kontroli dostępu to kolejny sposób ochrony tych informacji.

### Przeciążanie zasobów i usług

**Opis:** Agenci AI mogą korzystać z różnych narzędzi i usług, aby wykonywać zadania. Atakujący mogą wykorzystać tę możliwość do atakowania tych usług, wysyłając za pośrednictwem agenta AI dużą liczbę żądań, co może doprowadzić do awarii systemu lub wysokich kosztów.

**Środki zaradcze:** Wdróż zasady ograniczające liczbę żądań, które agent AI może wysyłać do usługi. Ograniczenie liczby tur rozmowy i żądań wysyłanych do agenta AI to kolejny sposób zapobiegania tego rodzaju atakom.

### Zatruwanie bazy wiedzy

**Opis:** Ten rodzaj ataku nie jest wymierzony bezpośrednio w agenta AI, lecz w bazę wiedzy i inne usługi, z których będzie korzystać agent. Może polegać na uszkodzeniu danych lub informacji wykorzystywanych przez agenta AI do wykonania zadania, co prowadzi do stronniczych lub niezamierzonych odpowiedzi dla użytkownika.

**Środki zaradcze:** Regularnie weryfikuj dane, z których agent AI będzie korzystać w swoich przepływach pracy. Zadbaj o to, by dostęp do tych danych był bezpieczny, a zmian dokonywały wyłącznie zaufane osoby, aby uniknąć tego rodzaju ataku.

### Kaskadowe błędy

**Opis:** Agenci AI korzystają z różnych narzędzi i usług, aby wykonywać zadania. Błędy spowodowane przez atakujących mogą prowadzić do awarii innych systemów połączonych z agentem AI, przez co atak może się rozprzestrzenić i być trudniejszy do zdiagnozowania.

**Środki zaradcze**: Jednym ze sposobów zapobiegania temu problemowi jest uruchamianie agenta AI w ograniczonym środowisku, na przykład wykonywanie zadań w kontenerze Docker, aby zapobiec bezpośrednim atakom na system. Innym sposobem zapobiegania poważniejszym awariom systemu jest utworzenie mechanizmów awaryjnych i logiki ponawiania prób na wypadek, gdy niektóre systemy zwrócą błąd.

## Człowiek w pętli

Innym skutecznym sposobem tworzenia godnych zaufania systemów agentów AI jest zastosowanie podejścia z udziałem człowieka w pętli. Tworzy ono przepływ, w którym użytkownicy mogą przekazywać agentom informacje zwrotne podczas działania. Użytkownicy pełnią w istocie rolę agentów w systemie wieloagentowym, zatwierdzając trwający proces lub go kończąc.

![Człowiek w pętli](../../../translated_images/pl/human-in-the-loop.5f0068a678f62f4f.webp)

Oto fragment kodu wykorzystujący Microsoft Agent Framework, który pokazuje, jak wdrożyć tę koncepcję:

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

Tworzenie godnych zaufania agentów AI wymaga starannego projektowania, solidnych zabezpieczeń i ciągłego doskonalenia. Dzięki wdrożeniu ustrukturyzowanych systemów meta-promptów, zrozumieniu potencjalnych zagrożeń i zastosowaniu strategii ograniczania ryzyka programiści mogą tworzyć bezpiecznych i skutecznych agentów AI. Ponadto podejście z udziałem człowieka w pętli pomaga zapewnić, że agenci AI pozostaną zgodni z potrzebami użytkowników, a jednocześnie ograniczy ryzyko. Wraz z dalszym rozwojem AI proaktywne podejście do bezpieczeństwa, prywatności i kwestii etycznych będzie kluczowe dla budowania zaufania i niezawodności systemów opartych na AI.

## Przykłady kodu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Instruktaż krok po kroku dotyczący struktury komunikatu systemowego opartej na meta-prompcie.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Mechanizmy zatwierdzania przed wykonaniem działania, klasyfikacja poziomów ryzyka i rejestrowanie audytowe na potrzeby godnych zaufania agentów.

### Masz więcej pytań dotyczących tworzenia godnych zaufania agentów AI?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) aby spotkać innych uczestników, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe materiały

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpowiedzialna AI w Microsoft Foundry</a>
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