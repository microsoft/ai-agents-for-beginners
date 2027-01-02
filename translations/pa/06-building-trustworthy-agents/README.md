[![ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ](../../../translated_images/pa/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

# ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ ਬਣਾਉਣਾ

## ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- ਸੁਰੱਖਿਅਤ ਅਤੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ AI ਏਜੰਟ ਬਣਾਉਣ ਅਤੇ ਤਾਇਨਾਤ ਕਰਨ ਦਾ ਤਰੀਕਾ
- AI ਏਜੰਟ ਵਿਕਸਿਤ ਕਰਦੇ ਸਮੇਂ ਮਹੱਤਵਪੂਰਨ ਸੁਰੱਖਿਆ ਵਿਚਾਰ
- AI ਏਜੰਟ ਵਿਕਸਿਤ ਕਰਦੇ ਸਮੇਂ ਡਾਟਾ ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੀ ਗੋਪਨੀਯਤਾ ਕਾਇਮ ਰੱਖਣ ਦਾ ਤਰੀਕਾ

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- AI ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਜੋਖਮਾਂ ਦੀ ਪਛਾਣ ਕਰਨਾ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਘਟਾਉਣਾ।
- ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਸੁਰੱਖਿਆ ਉਪਾਅ ਲਾਗੂ ਕਰਨਾ ਕਿ ਡਾਟਾ ਅਤੇ ਪਹੁੰਚ ਦਾ ਸਹੀ ਪ੍ਰਬੰਧਨ ਹੋਵੇ।
- ਅਜਿਹੇ AI ਏਜੰਟ ਬਣਾਉਣਾ ਜੋ ਡਾਟਾ ਦੀ ਗੋਪਨੀਯਤਾ ਕਾਇਮ ਰੱਖਣ ਅਤੇ ਵਧੀਆ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਦੇਣ।

## ਸੁਰੱਖਿਆ

ਆਓ ਪਹਿਲਾਂ ਸੁਰੱਖਿਅਤ ਏਜੰਟਿਕ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਬਾਰੇ ਵੇਖੀਏ। ਸੁਰੱਖਿਆ ਦਾ ਮਤਲਬ ਹੈ ਕਿ AI ਏਜੰਟ ਉਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰੇ ਜਿਵੇਂ ਉਸ ਨੂੰ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਏਜੰਟਿਕ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਨਿਰਮਾਤਾਵਾਂ ਵਜੋਂ, ਸਾਡੇ ਕੋਲ ਸੁਰੱਖਿਆ ਨੂੰ ਵੱਧ ਤੋਂ ਵੱਧ ਕਰਨ ਲਈ ਤਰੀਕੇ ਅਤੇ ਸਾਧਨ ਹਨ:

### ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਬਣਾਉਣਾ

ਜੇ ਤੁਸੀਂ ਕਦੇ ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ AI ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਈ ਹੈ (LLM)ਤਾਂ ਤੁਸੀਂ ਇੱਕ ਮਜ਼ਬੂਤ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਜਾਂ ਸਿਸਟਮ ਸੁਨੇਹਾ ਤਿਆਰ ਕਰਨ ਦੀ ਮਹੱਤਤਾ ਜਾਣਦੇ ਹੋਵੋਗੇ। ਇਹ ਪ੍ਰੌਂਪਟ ਉਹ ਮੈਟਾ ਨਿਯਮ, ਹਦਾਇਤਾਂ ਅਤੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਅਨੁਸਾਰ LLM ਵਰਤੋਂਕਾਰ ਅਤੇ ਡਾਟਾ ਨਾਲ ਸੰਪਰਕ ਕਰੇਗਾ।

AI ਏਜੰਟਾਂ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਹੋਰ ਵੀ ਮਹੱਤਵਪੂਰਨ ਹੁੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਸਾਡੇ ਵੱਲੋਂ ਤਿਆਰ ਕੀਤੇ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ AI ਏਜੰਟਾਂ ਨੂੰ ਬਹੁਤ ਖ਼ਾਸ ਹਦਾਇਤਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਵਰਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣ ਲਈ, ਅਸੀਂ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਇੱਕ ਜਾਂ ਵੱਧ ਏਜੰਟ ਬਣਾਉਣ ਵਾਸਤੇ ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਵਰਤ ਸਕਦੇ ਹਾਂ:

![ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਬਣਾਉਣਾ](../../../translated_images/pa/system-message-framework.3a97368c92d11d68.webp)

#### ਕਦਮ 1: ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹਾ ਬਣਾਓ 

ਮੈਟਾ ਪ੍ਰੌਂਪਟ ਦੀ ਵਰਤੋਂ ਇੱਕ LLM ਵੱਲੋਂ ਸਾਡੇ ਬਣਾਏ ਏਜੰਟਾਂ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਨ ਵਾਸਤੇ ਕੀਤੀ ਜਾਵੇਗੀ। ਅਸੀਂ ਇਸ ਨੂੰ ਇੱਕ ਟੈਂਪਲੇਟ ਵਜੋਂ ਤਿਆਰ ਕਰਦੇ ਹਾਂ ਤਾਂ ਜੋ ਲੋੜ ਪੈਣ 'ਤੇ ਕਈ ਏਜੰਟ ਕੁਸ਼ਲਤਾ ਨਾਲ ਬਣਾਏ ਜਾ ਸਕਣ।

ਇੱਥੇ ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹੇ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਹੈ ਜੋ ਅਸੀਂ LLM ਨੂੰ ਦੇਵਾਂਗੇ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ਕਦਮ 2: ਇੱਕ ਮੁੱਢਲਾ ਪ੍ਰੌਂਪਟ ਬਣਾਓ

ਅਗਲਾ ਕਦਮ AI ਏਜੰਟ ਦਾ ਵੇਰਵਾ ਦੇਣ ਲਈ ਇੱਕ ਮੁੱਢਲਾ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣਾ ਹੈ। ਇਸ ਵਿੱਚ ਏਜੰਟ ਦੀ ਭੂਮਿਕਾ, ਉਹ ਕੰਮ ਜੋ ਏਜੰਟ ਪੂਰੇ ਕਰੇਗਾ, ਅਤੇ ਏਜੰਟ ਦੀਆਂ ਹੋਰ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਸ਼ਾਮਲ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।

ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ਕਦਮ 3: LLM ਨੂੰ ਮੁੱਢਲਾ ਸਿਸਟਮ ਸੁਨੇਹਾ ਦਿਓ

ਹੁਣ ਅਸੀਂ ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਸਿਸਟਮ ਸੁਨੇਹੇ ਵਜੋਂ ਅਤੇ ਆਪਣੇ ਮੁੱਢਲੇ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਦੇ ਕੇ ਇਸ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾ ਸਕਦੇ ਹਾਂ।

ਇਸ ਨਾਲ ਅਜਿਹਾ ਸਿਸਟਮ ਸੁਨੇਹਾ ਤਿਆਰ ਹੋਵੇਗਾ ਜੋ ਸਾਡੇ AI ਏਜੰਟਾਂ ਦੀ ਰਹਿਨੁਮਾਈ ਕਰਨ ਲਈ ਹੋਰ ਵਧੀਆ ਢੰਗ ਨਾਲ ਬਣਾਇਆ ਗਿਆ ਹੋਵੇਗਾ:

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

#### ਕਦਮ 4: ਦੁਹਰਾਓ ਅਤੇ ਸੁਧਾਰੋ

ਇਸ ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਦਾ ਫ਼ਾਇਦਾ ਇਹ ਹੈ ਕਿ ਇਸ ਨਾਲ ਕਈ ਏਜੰਟਾਂ ਲਈ ਸਿਸਟਮ ਸੁਨੇਹੇ ਬਣਾਉਣ ਦਾ ਕੰਮ ਆਸਾਨੀ ਨਾਲ ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਤੁਹਾਡੇ ਸਿਸਟਮ ਸੁਨੇਹਿਆਂ ਨੂੰ ਸੁਧਾਰਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਬਹੁਤ ਘੱਟ ਹੁੰਦਾ ਹੈ ਕਿ ਕੋਈ ਸਿਸਟਮ ਸੁਨੇਹਾ ਤੁਹਾਡੇ ਪੂਰੇ ਵਰਤੋਂ-ਮਾਮਲੇ ਲਈ ਪਹਿਲੀ ਵਾਰ ਹੀ ਠੀਕ ਕੰਮ ਕਰੇ। ਮੁੱਢਲੇ ਸਿਸਟਮ ਸੁਨੇਹੇ ਵਿੱਚ ਛੋਟੇ ਬਦਲਾਅ ਅਤੇ ਸੁਧਾਰ ਕਰਕੇ ਅਤੇ ਇਸ ਨੂੰ ਸਿਸਟਮ ਰਾਹੀਂ ਚਲਾ ਕੇ ਨਤੀਜਿਆਂ ਦੀ ਤੁਲਨਾ ਅਤੇ ਮੁਲਾਂਕਣ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

## ਖ਼ਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ

ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ, ਆਪਣੇ AI ਏਜੰਟ ਨਾਲ ਜੁੜੇ ਜੋਖਮਾਂ ਅਤੇ ਖ਼ਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ ਅਤੇ ਘਟਾਉਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਆਓ AI ਏਜੰਟਾਂ ਲਈ ਕੁਝ ਵੱਖ-ਵੱਖ ਖ਼ਤਰਿਆਂ ਅਤੇ ਉਨ੍ਹਾਂ ਲਈ ਬਿਹਤਰ ਯੋਜਨਾ ਬਣਾਉਣ ਤੇ ਤਿਆਰੀ ਕਰਨ ਦੇ ਤਰੀਕਿਆਂ ਬਾਰੇ ਵੇਖੀਏ।

![ਖ਼ਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ](../../../translated_images/pa/understanding-threats.89edeada8a97fc0f.webp)

### ਕੰਮ ਅਤੇ ਹਦਾਇਤਾਂ

**ਵੇਰਵਾ:** ਹਮਲਾਵਰ ਪ੍ਰੌਂਪਟਾਂ ਰਾਹੀਂ ਜਾਂ ਇਨਪੁੱਟਾਂ ਨਾਲ ਛੇੜਛਾੜ ਕਰਕੇ AI ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ ਜਾਂ ਟੀਚਿਆਂ ਨੂੰ ਬਦਲਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਦੇ ਹਨ।

**ਬਚਾਅ**: AI ਏਜੰਟ ਵੱਲੋਂ ਪ੍ਰਕਿਰਿਆ ਕੀਤੇ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਖ਼ਤਰਨਾਕ ਪ੍ਰੌਂਪਟਾਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਜਾਂਚਾਂ ਅਤੇ ਇਨਪੁੱਟ ਫਿਲਟਰ ਲਾਗੂ ਕਰੋ। ਕਿਉਂਕਿ ਇਨ੍ਹਾਂ ਹਮਲਿਆਂ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਏਜੰਟ ਨਾਲ ਵਾਰ-ਵਾਰ ਸੰਪਰਕ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਗੱਲਬਾਤ ਦੇ ਵਾਰਾਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨਾ ਵੀ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ।

### ਨਾਜ਼ੁਕ ਸਿਸਟਮਾਂ ਤੱਕ ਪਹੁੰਚ

**ਵੇਰਵਾ**: ਜੇ ਕਿਸੇ AI ਏਜੰਟ ਨੂੰ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਸੰਭਾਲਣ ਵਾਲੇ ਸਿਸਟਮਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਹਮਲਾਵਰ ਏਜੰਟ ਅਤੇ ਇਨ੍ਹਾਂ ਸੇਵਾਵਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ ਨਾਲ ਛੇੜਛਾੜ ਕਰ ਸਕਦੇ ਹਨ। ਇਹ ਸਿੱਧੇ ਹਮਲੇ ਹੋ ਸਕਦੇ ਹਨ ਜਾਂ ਏਜੰਟ ਰਾਹੀਂ ਇਨ੍ਹਾਂ ਸਿਸਟਮਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹਾਸਲ ਕਰਨ ਦੀਆਂ ਅਸਿੱਧੀਆਂ ਕੋਸ਼ਿਸ਼ਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।

**ਬਚਾਅ**: ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਲਈ AI ਏਜੰਟਾਂ ਨੂੰ ਸਿਰਫ਼ ਲੋੜ ਅਨੁਸਾਰ ਹੀ ਸਿਸਟਮਾਂ ਤੱਕ ਪਹੁੰਚ ਮਿਲਣੀ ਚਾਹੀਦੀ ਹੈ। ਏਜੰਟ ਅਤੇ ਸਿਸਟਮ ਵਿਚਕਾਰ ਸੰਚਾਰ ਵੀ ਸੁਰੱਖਿਅਤ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਲਾਗੂ ਕਰਨਾ ਇਸ ਜਾਣਕਾਰੀ ਦੀ ਰੱਖਿਆ ਕਰਨ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

### ਸਰੋਤਾਂ ਅਤੇ ਸੇਵਾਵਾਂ 'ਤੇ ਅਤਿਅਧਿਕ ਬੋਝ

**ਵੇਰਵਾ:** AI ਏਜੰਟ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਵੱਖ-ਵੱਖ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੇ ਹਨ। ਹਮਲਾਵਰ AI ਏਜੰਟ ਰਾਹੀਂ ਬਹੁਤ ਵੱਡੀ ਗਿਣਤੀ ਵਿੱਚ ਬੇਨਤੀਆਂ ਭੇਜ ਕੇ ਇਨ੍ਹਾਂ ਸੇਵਾਵਾਂ 'ਤੇ ਹਮਲਾ ਕਰਨ ਲਈ ਇਸ ਸਮਰੱਥਾ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਸਿਸਟਮ ਫੇਲ੍ਹ ਹੋ ਸਕਦੇ ਹਨ ਜਾਂ ਖ਼ਰਚੇ ਬਹੁਤ ਵੱਧ ਸਕਦੇ ਹਨ।

**ਬਚਾਅ:** AI ਏਜੰਟ ਵੱਲੋਂ ਕਿਸੇ ਸੇਵਾ ਨੂੰ ਕੀਤੀਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨ ਲਈ ਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋ। AI ਏਜੰਟ ਨਾਲ ਗੱਲਬਾਤ ਦੇ ਵਾਰਾਂ ਅਤੇ ਉਸ ਨੂੰ ਕੀਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨਾ ਵੀ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ।

### ਗਿਆਨ ਅਧਾਰ ਨੂੰ ਜ਼ਹਿਰੀਲਾ ਕਰਨਾ

**ਵੇਰਵਾ:** ਇਸ ਕਿਸਮ ਦਾ ਹਮਲਾ ਸਿੱਧੇ ਤੌਰ 'ਤੇ AI ਏਜੰਟ ਨੂੰ ਨਿਸ਼ਾਨਾ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਸਗੋਂ ਗਿਆਨ ਅਧਾਰ ਅਤੇ ਹੋਰ ਉਨ੍ਹਾਂ ਸੇਵਾਵਾਂ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ AI ਏਜੰਟ ਕਰੇਗਾ। ਇਸ ਵਿੱਚ ਉਸ ਡਾਟਾ ਜਾਂ ਜਾਣਕਾਰੀ ਨੂੰ ਵਿਗਾੜਨਾ ਸ਼ਾਮਲ ਹੋ ਸਕਦਾ ਹੈ ਜਿਸ ਦੀ ਵਰਤੋਂ AI ਏਜੰਟ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਕਰੇਗਾ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰ ਨੂੰ ਪੱਖਪਾਤੀ ਜਾਂ ਅਣਚਾਹੇ ਜਵਾਬ ਮਿਲ ਸਕਦੇ ਹਨ।

**ਬਚਾਅ:** ਏਜੰਟ ਦੇ ਵਰਕਫਲੋ ਵਿੱਚ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਡਾਟਾ ਦੀ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰੋ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸ ਡਾਟਾ ਤੱਕ ਪਹੁੰਚ ਸੁਰੱਖਿਅਤ ਹੋਵੇ ਅਤੇ ਇਸ ਨੂੰ ਸਿਰਫ਼ ਭਰੋਸੇਯੋਗ ਵਿਅਕਤੀ ਹੀ ਬਦਲ ਸਕਣ, ਤਾਂ ਜੋ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲੇ ਤੋਂ ਬਚਿਆ ਜਾ ਸਕੇ।

### ਲੜੀਵਾਰ ਗਲਤੀਆਂ

**ਵੇਰਵਾ:** AI ਏਜੰਟ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਵੱਖ-ਵੱਖ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰਦੇ ਹਨ। ਹਮਲਾਵਰਾਂ ਕਾਰਨ ਹੋਈਆਂ ਗਲਤੀਆਂ ਉਨ੍ਹਾਂ ਹੋਰ ਸਿਸਟਮਾਂ ਨੂੰ ਫੇਲ੍ਹ ਕਰ ਸਕਦੀਆਂ ਹਨ ਜਿਨ੍ਹਾਂ ਨਾਲ AI ਏਜੰਟ ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ। ਇਸ ਨਾਲ ਹਮਲਾ ਹੋਰ ਵਿਆਪਕ ਹੋ ਸਕਦਾ ਹੈ ਅਤੇ ਸਮੱਸਿਆ ਦਾ ਨਿਪਟਾਰਾ ਕਰਨਾ ਔਖਾ ਹੋ ਸਕਦਾ ਹੈ।

**ਬਚਾਅ**: ਇਸ ਤੋਂ ਬਚਣ ਦਾ ਇੱਕ ਤਰੀਕਾ AI ਏਜੰਟ ਨੂੰ ਸੀਮਤ ਵਾਤਾਵਰਣ ਵਿੱਚ ਚਲਾਉਣਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਕੰਮ Docker ਕੰਟੇਨਰ ਵਿੱਚ ਕਰਵਾਉਣਾ, ਤਾਂ ਜੋ ਸਿਸਟਮ 'ਤੇ ਸਿੱਧੇ ਹਮਲੇ ਰੋਕੇ ਜਾ ਸਕਣ। ਜਦੋਂ ਕੁਝ ਸਿਸਟਮ ਗਲਤੀ ਨਾਲ ਜਵਾਬ ਦੇਣ, ਤਾਂ ਵੱਡੇ ਸਿਸਟਮ ਫੇਲ੍ਹ ਹੋਣ ਤੋਂ ਬਚਣ ਲਈ ਫ਼ਾਲਬੈਕ ਪ੍ਰਬੰਧ ਅਤੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਵਾਲਾ ਤਰਕ ਬਣਾਉਣਾ ਵੀ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

## ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ

ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ ਸਿਸਟਮ ਬਣਾਉਣ ਦਾ ਇੱਕ ਹੋਰ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਤਰੀਕਾ ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਹੈ। ਇਸ ਨਾਲ ਅਜਿਹਾ ਵਰਕਫਲੋ ਬਣਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਕਾਰਵਾਈ ਦੌਰਾਨ ਏਜੰਟਾਂ ਨੂੰ ਫੀਡਬੈਕ ਦੇ ਸਕਦੇ ਹਨ। ਵਰਤੋਂਕਾਰ ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ ਵਿੱਚ ਅਸਲ ਵਿੱਚ ਏਜੰਟਾਂ ਵਜੋਂ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਚੱਲ ਰਹੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੇ ਸਕਦੇ ਹਨ ਜਾਂ ਸਮਾਪਤ ਕਰ ਸਕਦੇ ਹਨ।

![ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ](../../../translated_images/pa/human-in-the-loop.5f0068a678f62f4f.webp)

ਇਸ ਧਾਰਨਾ ਨੂੰ ਲਾਗੂ ਕਰਨ ਦਾ ਤਰੀਕਾ ਦਿਖਾਉਣ ਲਈ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਇੱਕ ਕੋਡ ਸਨਿੱਪਟ ਇੱਥੇ ਹੈ:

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

## ਸਿੱਟਾ

ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਧਿਆਨ ਨਾਲ ਡਿਜ਼ਾਈਨ, ਮਜ਼ਬੂਤ ਸੁਰੱਖਿਆ ਉਪਾਅ ਅਤੇ ਲਗਾਤਾਰ ਸੁਧਾਰ ਲੋੜੀਂਦੇ ਹਨ। ਵਿਵਸਥਿਤ ਮੈਟਾ-ਪ੍ਰੌਂਪਟਿੰਗ ਸਿਸਟਮ ਲਾਗੂ ਕਰਕੇ, ਸੰਭਾਵੀ ਖ਼ਤਰਿਆਂ ਨੂੰ ਸਮਝ ਕੇ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਘਟਾਉਣ ਦੀਆਂ ਰਣਨੀਤੀਆਂ ਅਪਣਾ ਕੇ, ਡਿਵੈਲਪਰ ਸੁਰੱਖਿਅਤ ਅਤੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ AI ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹਨ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੀ ਪਹੁੰਚ ਸ਼ਾਮਲ ਕਰਨ ਨਾਲ ਜੋਖਮ ਘੱਟ ਕਰਦੇ ਹੋਏ ਇਹ ਯਕੀਨੀ ਬਣਦਾ ਹੈ ਕਿ AI ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਲੋੜਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਰਹਿਣ। AI ਦੇ ਵਿਕਾਸ ਦੇ ਨਾਲ-ਨਾਲ, ਸੁਰੱਖਿਆ, ਗੋਪਨੀਯਤਾ ਅਤੇ ਨੈਤਿਕ ਵਿਚਾਰਾਂ ਬਾਰੇ ਅਗਾਊਂ ਅਤੇ ਸਰਗਰਮ ਰਵੱਈਆ ਕਾਇਮ ਰੱਖਣਾ AI-ਆਧਾਰਿਤ ਸਿਸਟਮਾਂ ਵਿੱਚ ਭਰੋਸਾ ਅਤੇ ਭਰੋਸੇਯੋਗਤਾ ਵਧਾਉਣ ਲਈ ਅਹਿਮ ਹੋਵੇਗਾ।

## ਕੋਡ ਦੇ ਨਮੂਨੇ

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): ਮੈਟਾ-ਪ੍ਰੌਂਪਟ ਸਿਸਟਮ-ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਦਾ ਕਦਮ-ਦਰ-ਕਦਮ ਪ੍ਰਦਰਸ਼ਨ।
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): ਭਰੋਸੇਯੋਗ ਏਜੰਟਾਂ ਲਈ ਕਾਰਵਾਈ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਦੇ ਪੜਾਅ, ਜੋਖਮ ਪੱਧਰਾਂ ਅਨੁਸਾਰ ਵਰਗੀਕਰਨ ਅਤੇ ਆਡਿਟ ਲੌਗਿੰਗ।

### ਭਰੋਸੇਯੋਗ AI ਏਜੰਟ ਬਣਾਉਣ ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਸ਼ਾਮਲ ਹੋਵੋ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਆਪਣੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ।

## ਵਾਧੂ ਸਰੋਤ

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry ਲਈ ਜ਼ਿੰਮੇਵਾਰ AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry ਵਿੱਚ ਮੁਲਾਂਕਣ ਅਤੇ ਨਿਗਰਾਨੀਯੋਗਤਾ</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">ਸੁਰੱਖਿਆ ਸਿਸਟਮ ਸੁਨੇਹੇ</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ਜੋਖਮ ਮੁਲਾਂਕਣ ਟੈਂਪਲੇਟ</a>

## ਪਿਛਲਾ ਪਾਠ

[ਏਜੰਟਿਕ RAG](../05-agentic-rag/README.md)

## ਅਗਲਾ ਪਾਠ

[ਯੋਜਨਾ ਬਣਾਉਣ ਦਾ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->