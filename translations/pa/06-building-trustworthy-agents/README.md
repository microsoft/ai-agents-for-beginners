[![ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ](../../../translated_images/pa/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

# ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣਾ

## ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੇਗਾ:

- ਸੁਰੱਖਿਅਤ ਅਤੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਏਆਈ ਏਜੰਟ ਕਿਵੇਂ ਬਣਾਉਣੇ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨੇ ਹਨ
- ਏਆਈ ਏਜੰਟ ਵਿਕਸਿਤ ਕਰਦੇ ਸਮੇਂ ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਮਹੱਤਵਪੂਰਨ ਵਿਚਾਰ।
- ਏਆਈ ਏਜੰਟ ਵਿਕਸਿਤ ਕਰਦੇ ਸਮੇਂ ਡਾਟਾ ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੀ ਗੋਪਨੀਯਤਾ ਕਿਵੇਂ ਬਣਾਈ ਰੱਖਣੀ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਜਾਣੋਗੇ ਕਿ ਕਿਵੇਂ:

- ਏਆਈ ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਜੋਖਮਾਂ ਦੀ ਪਛਾਣ ਕਰਨੀ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਘਟਾਉਣਾ।
- ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਸੁਰੱਖਿਆ ਉਪਾਅ ਲਾਗੂ ਕਰਨੇ ਕਿ ਡਾਟਾ ਅਤੇ ਪਹੁੰਚ ਦਾ ਸਹੀ ਢੰਗ ਨਾਲ ਪ੍ਰਬੰਧਨ ਹੋਵੇ।
- ਅਜਿਹੇ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣੇ ਜੋ ਡਾਟਾ ਦੀ ਗੋਪਨੀਯਤਾ ਬਣਾਈ ਰੱਖਣ ਅਤੇ ਵਰਤੋਂਕਾਰ ਨੂੰ ਗੁਣਵੱਤਾਪੂਰਨ ਅਨੁਭਵ ਦੇਣ।

## ਸੁਰੱਖਿਆ

ਆਓ ਪਹਿਲਾਂ ਸੁਰੱਖਿਅਤ ਏਜੈਂਟਿਕ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਬਾਰੇ ਵੇਖੀਏ। ਸੁਰੱਖਿਆ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਏਆਈ ਏਜੰਟ ਉਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰੇ ਜਿਵੇਂ ਉਸਨੂੰ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਹੈ। ਏਜੈਂਟਿਕ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਨਿਰਮਾਤਾ ਹੋਣ ਦੇ ਨਾਤੇ, ਸਾਡੇ ਕੋਲ ਸੁਰੱਖਿਆ ਨੂੰ ਵੱਧ ਤੋਂ ਵੱਧ ਕਰਨ ਲਈ ਤਰੀਕੇ ਅਤੇ ਟੂਲ ਹਨ:

### ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਬਣਾਉਣਾ

ਜੇਕਰ ਤੁਸੀਂ ਕਦੇ Large Language Models (LLMs) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੋਈ ਏਆਈ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਈ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਜਾਣਦੇ ਹੋਵੋਗੇ ਕਿ ਇੱਕ ਮਜ਼ਬੂਤ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਜਾਂ ਸਿਸਟਮ ਸੁਨੇਹਾ ਡਿਜ਼ਾਈਨ ਕਰਨਾ ਕਿੰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਹ ਪ੍ਰੌਂਪਟ, LLM ਵੱਲੋਂ ਵਰਤੋਂਕਾਰ ਅਤੇ ਡਾਟਾ ਨਾਲ ਕਿਵੇਂ ਗੱਲਬਾਤ ਕੀਤੀ ਜਾਵੇਗੀ, ਇਸ ਲਈ ਮੈਟਾ ਨਿਯਮਾਂ, ਹਦਾਇਤਾਂ ਅਤੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਨੂੰ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ।

ਏਆਈ ਏਜੰਟਾਂ ਲਈ, ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਹੋਰ ਵੀ ਮਹੱਤਵਪੂਰਨ ਹੁੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਏਆਈ ਏਜੰਟਾਂ ਨੂੰ ਸਾਡੇ ਵੱਲੋਂ ਉਨ੍ਹਾਂ ਲਈ ਡਿਜ਼ਾਈਨ ਕੀਤੇ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਬਹੁਤ ਹੀ ਖਾਸ ਹਦਾਇਤਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਸਕੇਲੇਬਲ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣ ਲਈ, ਅਸੀਂ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਇੱਕ ਜਾਂ ਵੱਧ ਏਜੰਟ ਬਣਾਉਣ ਵਾਸਤੇ ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹਾਂ:

![ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਬਣਾਉਣਾ](../../../translated_images/pa/system-message-framework.3a97368c92d11d68.webp)

#### ਕਦਮ 1: ਇੱਕ ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹਾ ਬਣਾਓ 

ਮੈਟਾ ਪ੍ਰੌਂਪਟ ਦੀ ਵਰਤੋਂ LLM ਵੱਲੋਂ ਸਾਡੇ ਬਣਾਏ ਏਜੰਟਾਂ ਲਈ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣ ਵਾਸਤੇ ਕੀਤੀ ਜਾਵੇਗੀ। ਅਸੀਂ ਇਸਨੂੰ ਇੱਕ ਟੈਂਪਲੇਟ ਵਜੋਂ ਡਿਜ਼ਾਈਨ ਕਰਦੇ ਹਾਂ ਤਾਂ ਜੋ ਲੋੜ ਪੈਣ 'ਤੇ ਅਸੀਂ ਕੁਸ਼ਲਤਾ ਨਾਲ ਕਈ ਏਜੰਟ ਬਣਾ ਸਕੀਏ।

ਇੱਥੇ ਉਸ ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹੇ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਹੈ ਜੋ ਅਸੀਂ LLM ਨੂੰ ਦੇਵਾਂਗੇ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ਕਦਮ 2: ਇੱਕ ਬੁਨਿਆਦੀ ਪ੍ਰੌਂਪਟ ਬਣਾਓ

ਅਗਲਾ ਕਦਮ ਏਆਈ ਏਜੰਟ ਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਇੱਕ ਬੁਨਿਆਦੀ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣਾ ਹੈ। ਤੁਹਾਨੂੰ ਏਜੰਟ ਦੀ ਭੂਮਿਕਾ, ਉਹ ਕੰਮ ਜੋ ਏਜੰਟ ਪੂਰੇ ਕਰੇਗਾ, ਅਤੇ ਏਜੰਟ ਦੀਆਂ ਹੋਰ ਕੋਈ ਵੀ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਸ਼ਾਮਲ ਕਰਨੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।

ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ਕਦਮ 3: LLM ਨੂੰ ਬੁਨਿਆਦੀ ਸਿਸਟਮ ਸੁਨੇਹਾ ਦਿਓ

ਹੁਣ ਅਸੀਂ ਮੈਟਾ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਸਿਸਟਮ ਸੁਨੇਹੇ ਵਜੋਂ ਅਤੇ ਆਪਣੇ ਬੁਨਿਆਦੀ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਦੇ ਕੇ ਇਸ ਸਿਸਟਮ ਸੁਨੇਹੇ ਨੂੰ ਬਿਹਤਰ ਬਣਾ ਸਕਦੇ ਹਾਂ।

ਇਸ ਨਾਲ ਇੱਕ ਅਜਿਹਾ ਸਿਸਟਮ ਸੁਨੇਹਾ ਤਿਆਰ ਹੋਵੇਗਾ ਜੋ ਸਾਡੇ ਏਆਈ ਏਜੰਟਾਂ ਨੂੰ ਦਿਸ਼ਾ ਦੇਣ ਲਈ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਹੈ:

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

ਇਸ ਸਿਸਟਮ ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਦਾ ਲਾਭ ਇਹ ਹੈ ਕਿ ਕਈ ਏਜੰਟਾਂ ਲਈ ਸਿਸਟਮ ਸੁਨੇਹੇ ਬਣਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਵਧਾਇਆ ਜਾ ਸਕਦਾ ਹੈ ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਆਪਣੇ ਸਿਸਟਮ ਸੁਨੇਹਿਆਂ ਵਿੱਚ ਸੁਧਾਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਬਹੁਤ ਘੱਟ ਹੁੰਦਾ ਹੈ ਕਿ ਤੁਹਾਡੇ ਪੂਰੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਲਈ ਕੋਈ ਸਿਸਟਮ ਸੁਨੇਹਾ ਪਹਿਲੀ ਵਾਰ ਵਿੱਚ ਹੀ ਠੀਕ ਕੰਮ ਕਰੇ। ਬੁਨਿਆਦੀ ਸਿਸਟਮ ਸੁਨੇਹੇ ਵਿੱਚ ਬਦਲਾਅ ਕਰਕੇ ਅਤੇ ਉਸਨੂੰ ਸਿਸਟਮ ਰਾਹੀਂ ਚਲਾ ਕੇ ਛੋਟੇ ਸੁਧਾਰ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਤੁਹਾਨੂੰ ਨਤੀਜਿਆਂ ਦੀ ਤੁਲਨਾ ਅਤੇ ਮੁਲਾਂਕਣ ਕਰਨ ਦੇਵੇਗੀ।

## ਖਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ

ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣ ਲਈ, ਆਪਣੇ ਏਆਈ ਏਜੰਟ ਦੇ ਜੋਖਮਾਂ ਅਤੇ ਖਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ ਅਤੇ ਘਟਾਉਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਆਓ ਏਆਈ ਏਜੰਟਾਂ ਲਈ ਵੱਖ-ਵੱਖ ਖਤਰਿਆਂ ਵਿੱਚੋਂ ਕੁਝ ਹੀ ਵੇਖੀਏ ਅਤੇ ਇਹ ਵੀ ਕਿ ਤੁਸੀਂ ਉਨ੍ਹਾਂ ਲਈ ਬਿਹਤਰ ਯੋਜਨਾ ਅਤੇ ਤਿਆਰੀ ਕਿਵੇਂ ਕਰ ਸਕਦੇ ਹੋ।

![ਖਤਰਿਆਂ ਨੂੰ ਸਮਝਣਾ](../../../translated_images/pa/understanding-threats.89edeada8a97fc0f.webp)

### ਕੰਮ ਅਤੇ ਹਦਾਇਤ

**ਵਰਣਨ:** ਹਮਲਾਵਰ ਪ੍ਰੌਂਪਟਿੰਗ ਜਾਂ ਇਨਪੁੱਟਾਂ ਨਾਲ ਛੇੜਛਾੜ ਕਰਕੇ ਏਆਈ ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ ਜਾਂ ਟੀਚਿਆਂ ਨੂੰ ਬਦਲਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਦੇ ਹਨ।

**ਘਟਾਉਣ ਦੇ ਉਪਾਅ**: ਏਆਈ ਏਜੰਟ ਵੱਲੋਂ ਪ੍ਰਕਿਰਿਆ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਖਤਰਨਾਕ ਪ੍ਰੌਂਪਟਾਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂਚਾਂ ਅਤੇ ਇਨਪੁੱਟ ਫਿਲਟਰ ਲਾਗੂ ਕਰੋ। ਕਿਉਂਕਿ ਇਹਨਾਂ ਹਮਲਿਆਂ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਏਜੰਟ ਨਾਲ ਵਾਰ-ਵਾਰ ਗੱਲਬਾਤ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਗੱਲਬਾਤ ਦੇ ਮੋੜਾਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨਾ ਵੀ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ।

### ਮਹੱਤਵਪੂਰਨ ਸਿਸਟਮਾਂ ਤੱਕ ਪਹੁੰਚ

**ਵਰਣਨ**: ਜੇਕਰ ਕਿਸੇ ਏਆਈ ਏਜੰਟ ਕੋਲ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਸਟੋਰ ਕਰਨ ਵਾਲੇ ਸਿਸਟਮਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਹਮਲਾਵਰ ਏਜੰਟ ਅਤੇ ਇਹਨਾਂ ਸੇਵਾਵਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ ਨਾਲ ਛੇੜਛਾੜ ਕਰ ਸਕਦੇ ਹਨ। ਇਹ ਸਿੱਧੇ ਹਮਲੇ ਹੋ ਸਕਦੇ ਹਨ ਜਾਂ ਏਜੰਟ ਰਾਹੀਂ ਇਹਨਾਂ ਸਿਸਟਮਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹਾਸਲ ਕਰਨ ਦੀਆਂ ਅਸਿੱਧੀਆਂ ਕੋਸ਼ਿਸ਼ਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।

**ਘਟਾਉਣ ਦੇ ਉਪਾਅ**: ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਲਈ ਏਆਈ ਏਜੰਟਾਂ ਨੂੰ ਸਿਰਫ਼ ਲੋੜ ਅਨੁਸਾਰ ਹੀ ਸਿਸਟਮਾਂ ਤੱਕ ਪਹੁੰਚ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਏਜੰਟ ਅਤੇ ਸਿਸਟਮ ਵਿਚਕਾਰ ਸੰਚਾਰ ਵੀ ਸੁਰੱਖਿਅਤ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਲਾਗੂ ਕਰਨਾ ਇਸ ਜਾਣਕਾਰੀ ਦੀ ਰੱਖਿਆ ਕਰਨ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

### ਸਰੋਤਾਂ ਅਤੇ ਸੇਵਾਵਾਂ 'ਤੇ ਬਹੁਤ ਜ਼ਿਆਦਾ ਭਾਰ ਪਾਉਣਾ

**ਵਰਣਨ:** ਏਆਈ ਏਜੰਟ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਵੱਖ-ਵੱਖ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੇ ਹਨ। ਹਮਲਾਵਰ ਏਆਈ ਏਜੰਟ ਰਾਹੀਂ ਵੱਡੀ ਗਿਣਤੀ ਵਿੱਚ ਬੇਨਤੀਆਂ ਭੇਜ ਕੇ ਇਹਨਾਂ ਸੇਵਾਵਾਂ 'ਤੇ ਹਮਲਾ ਕਰਨ ਲਈ ਇਸ ਸਮਰੱਥਾ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਸਦੇ ਨਤੀਜੇ ਵਜੋਂ ਸਿਸਟਮ ਫੇਲ੍ਹ ਹੋ ਸਕਦੇ ਹਨ ਜਾਂ ਵੱਧ ਖਰਚੇ ਆ ਸਕਦੇ ਹਨ।

**ਘਟਾਉਣ ਦੇ ਉਪਾਅ:** ਅਜਿਹੀਆਂ ਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋ ਜੋ ਕਿਸੇ ਸੇਵਾ ਲਈ ਏਆਈ ਏਜੰਟ ਵੱਲੋਂ ਕੀਤੀਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨ। ਗੱਲਬਾਤ ਦੇ ਮੋੜਾਂ ਅਤੇ ਤੁਹਾਡੇ ਏਆਈ ਏਜੰਟ ਨੂੰ ਕੀਤੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਨਾ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

### ਨੌਲਿਜ ਬੇਸ ਨੂੰ ਦੂਸ਼ਿਤ ਕਰਨਾ

**ਵਰਣਨ:** ਇਸ ਕਿਸਮ ਦਾ ਹਮਲਾ ਏਆਈ ਏਜੰਟ ਨੂੰ ਸਿੱਧਾ ਨਿਸ਼ਾਨਾ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਸਗੋਂ ਨੌਲਿਜ ਬੇਸ ਅਤੇ ਹੋਰ ਸੇਵਾਵਾਂ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਏਆਈ ਏਜੰਟ ਕਰੇਗਾ। ਇਸ ਵਿੱਚ ਉਸ ਡਾਟਾ ਜਾਂ ਜਾਣਕਾਰੀ ਨੂੰ ਖਰਾਬ ਕਰਨਾ ਸ਼ਾਮਲ ਹੋ ਸਕਦਾ ਹੈ ਜਿਸਦੀ ਵਰਤੋਂ ਏਆਈ ਏਜੰਟ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਕਰੇਗਾ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰ ਨੂੰ ਪੱਖਪਾਤੀ ਜਾਂ ਅਣਚਾਹੇ ਜਵਾਬ ਮਿਲ ਸਕਦੇ ਹਨ।

**ਘਟਾਉਣ ਦੇ ਉਪਾਅ:** ਏਆਈ ਏਜੰਟ ਵੱਲੋਂ ਆਪਣੇ ਵਰਕਫਲੋ ਵਿੱਚ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਡਾਟਾ ਦੀ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸ ਡਾਟਾ ਤੱਕ ਪਹੁੰਚ ਸੁਰੱਖਿਅਤ ਹੋਵੇ ਅਤੇ ਇਸਨੂੰ ਸਿਰਫ਼ ਭਰੋਸੇਯੋਗ ਵਿਅਕਤੀ ਹੀ ਬਦਲਣ, ਤਾਂ ਜੋ ਇਸ ਕਿਸਮ ਦੇ ਹਮਲੇ ਤੋਂ ਬਚਿਆ ਜਾ ਸਕੇ।

### ਲੜੀਵਾਰ ਗਲਤੀਆਂ

**ਵਰਣਨ:** ਏਆਈ ਏਜੰਟ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਕਈ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰਦੇ ਹਨ। ਹਮਲਾਵਰਾਂ ਕਾਰਨ ਹੋਈਆਂ ਗਲਤੀਆਂ ਹੋਰ ਉਹਨਾਂ ਸਿਸਟਮਾਂ ਨੂੰ ਫੇਲ੍ਹ ਕਰ ਸਕਦੀਆਂ ਹਨ ਜਿਨ੍ਹਾਂ ਨਾਲ ਏਆਈ ਏਜੰਟ ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਹਮਲਾ ਹੋਰ ਵਿਆਪਕ ਹੋ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਮੱਸਿਆ ਦਾ ਪਤਾ ਲਗਾਉਣਾ ਔਖਾ ਹੋ ਜਾਂਦਾ ਹੈ।

**ਘਟਾਉਣ ਦੇ ਉਪਾਅ**: ਇਸ ਤੋਂ ਬਚਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਏਆਈ ਏਜੰਟ ਨੂੰ ਸੀਮਤ ਵਾਤਾਵਰਣ ਵਿੱਚ ਚਲਾਉਣਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਸਿੱਧੇ ਸਿਸਟਮ ਹਮਲਿਆਂ ਨੂੰ ਰੋਕਣ ਲਈ ਕੰਮ Docker ਕੰਟੇਨਰ ਵਿੱਚ ਕਰਵਾਉਣਾ। ਜਦੋਂ ਕੁਝ ਸਿਸਟਮ ਗਲਤੀ ਨਾਲ ਜਵਾਬ ਦਿੰਦੇ ਹਨ, ਤਾਂ ਬਦਲਵੇਂ ਤਰੀਕੇ ਅਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਵਾਲਾ ਤਰਕ ਬਣਾਉਣਾ ਵੱਡੀਆਂ ਸਿਸਟਮ ਅਸਫਲਤਾਵਾਂ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

## ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਮਨੁੱਖ ਦੀ ਭਾਗੀਦਾਰੀ

ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ ਸਿਸਟਮ ਬਣਾਉਣ ਦਾ ਇੱਕ ਹੋਰ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਤਰੀਕਾ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਮਨੁੱਖ ਨੂੰ ਸ਼ਾਮਲ ਕਰਨਾ ਹੈ। ਇਸ ਨਾਲ ਅਜਿਹਾ ਪ੍ਰਵਾਹ ਬਣਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਕੰਮ ਚੱਲਣ ਦੌਰਾਨ ਏਜੰਟਾਂ ਨੂੰ ਫੀਡਬੈਕ ਦੇ ਸਕਦੇ ਹਨ। ਵਰਤੋਂਕਾਰ ਅਸਲ ਵਿੱਚ ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ ਵਿੱਚ ਏਜੰਟਾਂ ਵਜੋਂ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਚੱਲ ਰਹੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦੇ ਕੇ ਜਾਂ ਖਤਮ ਕਰਕੇ ਯੋਗਦਾਨ ਪਾਉਂਦੇ ਹਨ।

![ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਮਨੁੱਖ ਦੀ ਭਾਗੀਦਾਰੀ](../../../translated_images/pa/human-in-the-loop.5f0068a678f62f4f.webp)

ਇੱਥੇ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਇੱਕ ਕੋਡ ਸਨਿੱਪਟ ਹੈ, ਜੋ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਇਹ ਸੰਕਲਪ ਕਿਵੇਂ ਲਾਗੂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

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

ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਸਾਵਧਾਨੀਪੂਰਵਕ ਡਿਜ਼ਾਈਨ, ਮਜ਼ਬੂਤ ਸੁਰੱਖਿਆ ਉਪਾਅ ਅਤੇ ਨਿਰੰਤਰ ਦੁਹਰਾਅ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਵਿਵਸਥਿਤ ਮੈਟਾ ਪ੍ਰੌਂਪਟਿੰਗ ਸਿਸਟਮ ਲਾਗੂ ਕਰਕੇ, ਸੰਭਾਵੀ ਖਤਰਿਆਂ ਨੂੰ ਸਮਝ ਕੇ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਘਟਾਉਣ ਦੀਆਂ ਰਣਨੀਤੀਆਂ ਅਪਣਾ ਕੇ, ਡਿਵੈਲਪਰ ਸੁਰੱਖਿਅਤ ਅਤੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਦੋਵੇਂ ਤਰ੍ਹਾਂ ਦੇ ਏਆਈ ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹਨ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਮਨੁੱਖ ਨੂੰ ਸ਼ਾਮਲ ਕਰਨ ਦਾ ਤਰੀਕਾ ਅਪਣਾਉਣ ਨਾਲ ਇਹ ਯਕੀਨੀ ਬਣਦਾ ਹੈ ਕਿ ਜੋਖਮ ਘੱਟ ਕਰਦੇ ਹੋਏ ਏਆਈ ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਕੰਮ ਕਰਦੇ ਰਹਿਣ। ਜਿਵੇਂ-ਜਿਵੇਂ ਏਆਈ ਵਿਕਸਿਤ ਹੁੰਦੀ ਰਹਿੰਦੀ ਹੈ, ਸੁਰੱਖਿਆ, ਗੋਪਨੀਯਤਾ ਅਤੇ ਨੈਤਿਕ ਵਿਚਾਰਾਂ ਬਾਰੇ ਸਰਗਰਮ ਰੁਖ ਬਣਾਈ ਰੱਖਣਾ, ਏਆਈ-ਆਧਾਰਿਤ ਸਿਸਟਮਾਂ ਵਿੱਚ ਭਰੋਸਾ ਅਤੇ ਭਰੋਸੇਯੋਗਤਾ ਨੂੰ ਉਤਸ਼ਾਹਿਤ ਕਰਨ ਲਈ ਅਹਿਮ ਹੋਵੇਗਾ।

## ਕੋਡ ਦੇ ਨਮੂਨੇ

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): ਮੈਟਾ-ਪ੍ਰੌਂਪਟ ਸਿਸਟਮ-ਸੁਨੇਹਾ ਫਰੇਮਵਰਕ ਦਾ ਕਦਮ-ਦਰ-ਕਦਮ ਪ੍ਰਦਰਸ਼ਨ।
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): ਭਰੋਸੇਯੋਗ ਏਜੰਟਾਂ ਲਈ ਕਾਰਵਾਈ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਦੇ ਪੜਾਅ, ਜੋਖਮ ਪੱਧਰੀਕਰਨ ਅਤੇ ਆਡਿਟ ਲੌਗਿੰਗ।

### ਭਰੋਸੇਯੋਗ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣ ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਏਆਈ ਏਜੰਟਾਂ ਬਾਰੇ ਆਪਣੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਨਾਲ ਜੁੜੋ।

## ਵਾਧੂ ਸਰੋਤ

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਏਆਈ</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry ਵਿੱਚ ਮੁਲਾਂਕਣ ਅਤੇ ਨਿਰੀਖਣਯੋਗਤਾ</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">ਸੁਰੱਖਿਆ ਸਿਸਟਮ ਸੁਨੇਹੇ</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ਜੋਖਮ ਮੁਲਾਂਕਣ ਟੈਂਪਲੇਟ</a>

## ਪਿਛਲਾ ਪਾਠ

[ਏਜੈਂਟਿਕ RAG](../05-agentic-rag/README.md)

## ਅਗਲਾ ਪਾਠ

[ਯੋਜਨਾ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->