[![ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳು](../../../translated_images/kn/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ಈ ಪಾಠದ ವೀಡಿಯೊವನ್ನು ವೀಕ್ಷಿಸಲು ಮೇಲಿನ ಚಿತ್ರವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ)_

# ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

## ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ವಿಷಯಗಳು:

- ಸುರಕ್ಷಿತ ಮತ್ತು ಪರಿಣಾಮಕಾರಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು ಮತ್ತು ನಿಯೋಜಿಸುವುದು
- AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಅಭಿವೃದ್ಧಿಪಡಿಸುವಾಗ ಗಮನಿಸಬೇಕಾದ ಪ್ರಮುಖ ಭದ್ರತಾ ಅಂಶಗಳು.
- AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಅಭಿವೃದ್ಧಿಪಡಿಸುವಾಗ ಡೇಟಾ ಮತ್ತು ಬಳಕೆದಾರರ ಗೌಪ್ಯತೆಯನ್ನು ಕಾಪಾಡುವುದು.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮಗೆ ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- AI ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸುವಾಗ ಅಪಾಯಗಳನ್ನು ಗುರುತಿಸಿ ತಗ್ಗಿಸುವುದು.
- ಡೇಟಾ ಮತ್ತು ಪ್ರವೇಶವನ್ನು ಸರಿಯಾಗಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಲು ಭದ್ರತಾ ಕ್ರಮಗಳನ್ನು ಜಾರಿಗೊಳಿಸುವುದು.
- ಡೇಟಾ ಗೌಪ್ಯತೆಯನ್ನು ಕಾಪಾಡುವ ಮತ್ತು ಗುಣಮಟ್ಟದ ಬಳಕೆದಾರ ಅನುಭವವನ್ನು ಒದಗಿಸುವ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು.

## ಸುರಕ್ಷತೆ

ಮೊದಲು, ಸುರಕ್ಷಿತ ಏಜೆಂಟಿಕ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದನ್ನು ನೋಡೋಣ. ಸುರಕ್ಷತೆ ಎಂದರೆ AI ಏಜೆಂಟ್ ವಿನ್ಯಾಸಗೊಳಿಸಿದಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದು. ಏಜೆಂಟಿಕ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ನಿರ್ಮಾತೃಗಳಾಗಿ, ಸುರಕ್ಷತೆಯನ್ನು ಗರಿಷ್ಠಗೊಳಿಸಲು ನಮ್ಮಲ್ಲಿ ವಿಧಾನಗಳು ಮತ್ತು ಸಾಧನಗಳಿವೆ:

### ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಚೌಕಟ್ಟನ್ನು ನಿರ್ಮಿಸುವುದು

ನೀವು ಎಂದಾದರೂ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ AI ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿದ್ದರೆ (LLMs), ದೃಢವಾದ ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್ ಅಥವಾ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸುವುದರ ಮಹತ್ವ ನಿಮಗೆ ತಿಳಿದಿರುತ್ತದೆ. LLM ಬಳಕೆದಾರರು ಮತ್ತು ಡೇಟಾದೊಂದಿಗೆ ಹೇಗೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ ಎಂಬುದಕ್ಕೆ ಈ ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮೆಟಾ ನಿಯಮಗಳು, ಸೂಚನೆಗಳು ಮತ್ತು ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತವೆ.

AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್ ಇನ್ನೂ ಹೆಚ್ಚು ಮುಖ್ಯ, ಏಕೆಂದರೆ ನಾವು ಅವುಗಳಿಗಾಗಿ ವಿನ್ಯಾಸಗೊಳಿಸಿದ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಅತ್ಯಂತ ನಿರ್ದಿಷ್ಟ ಸೂಚನೆಗಳು ಬೇಕಾಗುತ್ತವೆ.

ವಿಸ್ತರಿಸಬಹುದಾದ ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸಲು, ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಚೌಕಟ್ಟನ್ನು ಬಳಸಬಹುದು:

![ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಚೌಕಟ್ಟನ್ನು ನಿರ್ಮಿಸುವುದು](../../../translated_images/kn/system-message-framework.3a97368c92d11d68.webp)

#### ಹಂತ 1: ಮೆಟಾ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ರಚಿಸಿ 

ನಾವು ರಚಿಸುವ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸಲು LLM ಈ ಮೆಟಾ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದಲ್ಲಿ ಅನೇಕ ಏಜೆಂಟ್‌ಗಳನ್ನು ಸಮರ್ಥವಾಗಿ ರಚಿಸಲು ಸಾಧ್ಯವಾಗುವಂತೆ ಇದನ್ನು ಟೆಂಪ್ಲೇಟ್ ಆಗಿ ವಿನ್ಯಾಸಗೊಳಿಸುತ್ತೇವೆ.

LLM‌ಗೆ ನೀಡಬಹುದಾದ ಮೆಟಾ ಸಿಸ್ಟಮ್ ಸಂದೇಶದ ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ಹಂತ 2: ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ರಚಿಸಿ

ಮುಂದಿನ ಹಂತವೆಂದರೆ AI ಏಜೆಂಟ್ ಅನ್ನು ವಿವರಿಸುವ ಮೂಲ ಪ್ರಾಂಪ್ಟ್ ರಚಿಸುವುದು. ಏಜೆಂಟ್‌ನ ಪಾತ್ರ, ಅದು ಪೂರ್ಣಗೊಳಿಸುವ ಕಾರ್ಯಗಳು ಮತ್ತು ಅದರ ಇತರ ಜವಾಬ್ದಾರಿಗಳನ್ನು ಸೇರಿಸಬೇಕು.

ಇಲ್ಲಿದೆ ಒಂದು ಉದಾಹರಣೆ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ಹಂತ 3: LLM‌ಗೆ ಮೂಲ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ಒದಗಿಸಿ

ಈಗ ಮೆಟಾ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ಸಿಸ್ಟಮ್ ಸಂದೇಶವಾಗಿ ಮತ್ತು ನಮ್ಮ ಮೂಲ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಈ ಸಿಸ್ಟಮ್ ಸಂದೇಶವನ್ನು ಸುಧಾರಿಸಬಹುದು.

ಇದರಿಂದ ನಮ್ಮ AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಲು ಉತ್ತಮವಾಗಿ ವಿನ್ಯಾಸಗೊಳಿಸಲಾದ ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಸೃಷ್ಟಿಯಾಗುತ್ತದೆ:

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

#### ಹಂತ 4: ಪುನರಾವರ್ತಿಸಿ ಮತ್ತು ಸುಧಾರಿಸಿ

ಈ ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಚೌಕಟ್ಟಿನ ಪ್ರಯೋಜನವೆಂದರೆ, ಅನೇಕ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಸಿಸ್ಟಮ್ ಸಂದೇಶಗಳನ್ನು ಸುಲಭವಾಗಿ ದೊಡ್ಡ ಪ್ರಮಾಣದಲ್ಲಿ ರಚಿಸಬಹುದು ಮತ್ತು ಕಾಲಕ್ರಮೇಣ ಅವುಗಳನ್ನು ಸುಧಾರಿಸಬಹುದು. ನಿಮ್ಮ ಸಂಪೂರ್ಣ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಮೊದಲ ಪ್ರಯತ್ನದಲ್ಲೇ ಸರಿಯಾಗಿ ಕೆಲಸ ಮಾಡುವ ಸಿಸ್ಟಮ್ ಸಂದೇಶ ಸಿಗುವುದು ಅಪರೂಪ. ಮೂಲ ಸಿಸ್ಟಮ್ ಸಂದೇಶದಲ್ಲಿ ಸಣ್ಣ ಬದಲಾವಣೆಗಳು ಮತ್ತು ಸುಧಾರಣೆಗಳನ್ನು ಮಾಡಿ, ಅದನ್ನು ಸಿಸ್ಟಮ್ ಮೂಲಕ ಚಲಾಯಿಸುವುದರಿಂದ ಫಲಿತಾಂಶಗಳನ್ನು ಹೋಲಿಸಿ ಮೌಲ್ಯಮಾಪನ ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.

## ಬೆದರಿಕೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು, ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗೆ ಇರುವ ಅಪಾಯಗಳು ಮತ್ತು ಬೆದರಿಕೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡು ತಗ್ಗಿಸುವುದು ಮುಖ್ಯ. AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಎದುರಾಗುವ ವಿವಿಧ ಬೆದರಿಕೆಗಳಲ್ಲಿ ಕೆಲವನ್ನು ಮತ್ತು ಅವುಗಳಿಗೆ ಉತ್ತಮವಾಗಿ ಯೋಜಿಸಿ ಸಿದ್ಧರಾಗುವ ವಿಧಾನಗಳನ್ನು ನೋಡೋಣ.

![ಬೆದರಿಕೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು](../../../translated_images/kn/understanding-threats.89edeada8a97fc0f.webp)

### ಕಾರ್ಯ ಮತ್ತು ಸೂಚನೆ

**ವಿವರಣೆ:** ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಅಥವಾ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಕುಶಲತೆಯಿಂದ ಬದಲಾಯಿಸುವ ಮೂಲಕ AI ಏಜೆಂಟ್‌ನ ಸೂಚನೆಗಳು ಅಥವಾ ಗುರಿಗಳನ್ನು ಬದಲಿಸಲು ದಾಳಿಕೋರರು ಪ್ರಯತ್ನಿಸುತ್ತಾರೆ.

**ತಗ್ಗಿಸುವಿಕೆ**: AI ಏಜೆಂಟ್ ಅವುಗಳನ್ನು ಸಂಸ್ಕರಿಸುವ ಮೊದಲು ಅಪಾಯಕಾರಿಯಾಗಿರಬಹುದಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಮಾನ್ಯತಾ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು ಇನ್‌ಪುಟ್ ಫಿಲ್ಟರ್‌ಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ. ಈ ದಾಳಿಗಳಿಗೆ ಸಾಮಾನ್ಯವಾಗಿ ಏಜೆಂಟ್‌ನೊಂದಿಗೆ ಪದೇಪದೇ ಸಂವಹನ ಅಗತ್ಯವಿರುವುದರಿಂದ, ಸಂಭಾಷಣೆಯಲ್ಲಿನ ಸುತ್ತುಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಿತಿಗೊಳಿಸುವುದೂ ಇಂತಹ ದಾಳಿಗಳನ್ನು ತಡೆಯುವ ಮತ್ತೊಂದು ವಿಧಾನವಾಗಿದೆ.

### ನಿರ್ಣಾಯಕ ವ್ಯವಸ್ಥೆಗಳ ಪ್ರವೇಶ

**ವಿವರಣೆ**: AI ಏಜೆಂಟ್‌ಗೆ ಸೂಕ್ಷ್ಮ ಡೇಟಾವನ್ನು ಸಂಗ್ರಹಿಸುವ ವ್ಯವಸ್ಥೆಗಳು ಮತ್ತು ಸೇವೆಗಳ ಪ್ರವೇಶವಿದ್ದರೆ, ಏಜೆಂಟ್ ಮತ್ತು ಆ ಸೇವೆಗಳ ನಡುವಿನ ಸಂವಹನವನ್ನು ದಾಳಿಕೋರರು ದುರ್ಬಳಕೆ ಮಾಡಬಹುದು. ಇವು ನೇರ ದಾಳಿಗಳಾಗಿರಬಹುದು ಅಥವಾ ಏಜೆಂಟ್ ಮೂಲಕ ಈ ವ್ಯವಸ್ಥೆಗಳ ಕುರಿತು ಮಾಹಿತಿ ಪಡೆಯುವ ಪರೋಕ್ಷ ಪ್ರಯತ್ನಗಳಾಗಿರಬಹುದು.

**ತಗ್ಗಿಸುವಿಕೆ**: ಇಂತಹ ದಾಳಿಗಳನ್ನು ತಡೆಯಲು, AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಅಗತ್ಯವಿರುವ ವ್ಯವಸ್ಥೆಗಳ ಪ್ರವೇಶವನ್ನಷ್ಟೇ ನೀಡಬೇಕು. ಏಜೆಂಟ್ ಮತ್ತು ವ್ಯವಸ್ಥೆಯ ನಡುವಿನ ಸಂವಹನವೂ ಸುರಕ್ಷಿತವಾಗಿರಬೇಕು. ದೃಢೀಕರಣ ಮತ್ತು ಪ್ರವೇಶ ನಿಯಂತ್ರಣವನ್ನು ಜಾರಿಗೊಳಿಸುವುದು ಈ ಮಾಹಿತಿಯನ್ನು ರಕ್ಷಿಸುವ ಮತ್ತೊಂದು ಮಾರ್ಗವಾಗಿದೆ.

### ಸಂಪನ್ಮೂಲ ಮತ್ತು ಸೇವೆಗಳ ಮೇಲೆ ಅತಿಯಾದ ಹೊರೆ

**ವಿವರಣೆ:** ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು AI ಏಜೆಂಟ್‌ಗಳು ವಿವಿಧ ಸಾಧನಗಳು ಮತ್ತು ಸೇವೆಗಳನ್ನು ಪ್ರವೇಶಿಸಬಹುದು. AI ಏಜೆಂಟ್ ಮೂಲಕ ಹೆಚ್ಚಿನ ಸಂಖ್ಯೆಯ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸಿ, ವ್ಯವಸ್ಥೆಯ ವೈಫಲ್ಯ ಅಥವಾ ಹೆಚ್ಚಿನ ವೆಚ್ಚಕ್ಕೆ ಕಾರಣವಾಗುವಂತೆ ದಾಳಿಕೋರರು ಈ ಸಾಮರ್ಥ್ಯವನ್ನು ಬಳಸಬಹುದು.

**ತಗ್ಗಿಸುವಿಕೆ:** AI ಏಜೆಂಟ್ ಸೇವೆಗೆ ಮಾಡಬಹುದಾದ ವಿನಂತಿಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಿತಿಗೊಳಿಸುವ ನೀತಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ. ಸಂಭಾಷಣೆಯ ಸುತ್ತುಗಳ ಸಂಖ್ಯೆ ಮತ್ತು ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುವ ವಿನಂತಿಗಳನ್ನು ಮಿತಿಗೊಳಿಸುವುದೂ ಇಂತಹ ದಾಳಿಗಳನ್ನು ತಡೆಯುವ ಮತ್ತೊಂದು ವಿಧಾನವಾಗಿದೆ.

### ಜ್ಞಾನಾಧಾರಕ್ಕೆ ವಿಷಪ್ರಯೋಗ

**ವಿವರಣೆ:** ಈ ರೀತಿಯ ದಾಳಿಯು AI ಏಜೆಂಟ್ ಅನ್ನು ನೇರವಾಗಿ ಗುರಿಯಾಗಿಸದೆ, AI ಏಜೆಂಟ್ ಬಳಸುವ ಜ್ಞಾನಾಧಾರ ಮತ್ತು ಇತರ ಸೇವೆಗಳನ್ನು ಗುರಿಯಾಗಿಸುತ್ತದೆ. ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು AI ಏಜೆಂಟ್ ಬಳಸುವ ಡೇಟಾ ಅಥವಾ ಮಾಹಿತಿಯನ್ನು ಹಾಳುಮಾಡುವುದು ಇದರಲ್ಲಿ ಸೇರಿರಬಹುದು; ಇದರಿಂದ ಬಳಕೆದಾರರಿಗೆ ಪಕ್ಷಪಾತಪೂರಿತ ಅಥವಾ ಅನುದ್ದೇಶಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳು ದೊರೆಯಬಹುದು.

**ತಗ್ಗಿಸುವಿಕೆ:** AI ಏಜೆಂಟ್ ತನ್ನ ಕಾರ್ಯಪ್ರವಾಹಗಳಲ್ಲಿ ಬಳಸುವ ಡೇಟಾವನ್ನು ನಿಯಮಿತವಾಗಿ ಪರಿಶೀಲಿಸಿ. ಈ ರೀತಿಯ ದಾಳಿಯನ್ನು ತಪ್ಪಿಸಲು, ಈ ಡೇಟಾದ ಪ್ರವೇಶ ಸುರಕ್ಷಿತವಾಗಿದೆ ಮತ್ತು ವಿಶ್ವಾಸಾರ್ಹ ವ್ಯಕ್ತಿಗಳಿಂದ ಮಾತ್ರ ಬದಲಾಯಿಸಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

### ಸರಣಿ ದೋಷಗಳು

**ವಿವರಣೆ:** ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು AI ಏಜೆಂಟ್‌ಗಳು ವಿವಿಧ ಸಾಧನಗಳು ಮತ್ತು ಸೇವೆಗಳನ್ನು ಪ್ರವೇಶಿಸುತ್ತವೆ. ದಾಳಿಕೋರರಿಂದ ಉಂಟಾಗುವ ದೋಷಗಳು AI ಏಜೆಂಟ್ ಸಂಪರ್ಕ ಹೊಂದಿರುವ ಇತರ ವ್ಯವಸ್ಥೆಗಳ ವೈಫಲ್ಯಕ್ಕೆ ಕಾರಣವಾಗಬಹುದು; ಇದರಿಂದ ದಾಳಿ ಇನ್ನಷ್ಟು ವ್ಯಾಪಕವಾಗಿ ಹರಡಿ, ದೋಷನಿವಾರಣೆ ಕಷ್ಟವಾಗಬಹುದು.

**ತಗ್ಗಿಸುವಿಕೆ**: ಇದನ್ನು ತಪ್ಪಿಸುವ ಒಂದು ವಿಧಾನವೆಂದರೆ AI ಏಜೆಂಟ್ ಅನ್ನು ಸೀಮಿತ ಪರಿಸರದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವಂತೆ ಮಾಡುವುದು; ಉದಾಹರಣೆಗೆ, ನೇರ ಸಿಸ್ಟಮ್ ದಾಳಿಗಳನ್ನು ತಡೆಯಲು ಕಾರ್ಯಗಳನ್ನು Docker ಕಂಟೇನರ್‌ನಲ್ಲಿ ನಿರ್ವಹಿಸುವುದು. ಕೆಲವು ವ್ಯವಸ್ಥೆಗಳು ದೋಷದೊಂದಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸಿದಾಗ ಪರ್ಯಾಯ ಕಾರ್ಯವಿಧಾನಗಳು ಮತ್ತು ಮರುಪ್ರಯತ್ನ ತರ್ಕವನ್ನು ರಚಿಸುವುದೂ ದೊಡ್ಡ ಮಟ್ಟದ ಸಿಸ್ಟಮ್ ವೈಫಲ್ಯಗಳನ್ನು ತಡೆಯುವ ಮತ್ತೊಂದು ವಿಧಾನವಾಗಿದೆ.

## ಮಾನವ-ಮಧ್ಯಸ್ಥಿಕೆ

ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ನಿರ್ಮಿಸುವ ಮತ್ತೊಂದು ಪರಿಣಾಮಕಾರಿ ವಿಧಾನವೆಂದರೆ ಮಾನವ-ಮಧ್ಯಸ್ಥಿಕೆಯನ್ನು ಬಳಸುವುದು. ಇದು ಕಾರ್ಯಾಚರಣೆಯ ಸಮಯದಲ್ಲಿ ಬಳಕೆದಾರರು ಏಜೆಂಟ್‌ಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡಬಹುದಾದ ಪ್ರಕ್ರಿಯೆಯನ್ನು ರೂಪಿಸುತ್ತದೆ. ಬಳಕೆದಾರರು ಮೂಲತಃ ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಯಲ್ಲಿನ ಏಜೆಂಟ್‌ಗಳಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸಿ, ನಡೆಯುತ್ತಿರುವ ಪ್ರಕ್ರಿಯೆಗೆ ಅನುಮೋದನೆ ನೀಡುತ್ತಾರೆ ಅಥವಾ ಅದನ್ನು ಕೊನೆಗೊಳಿಸುತ್ತಾರೆ.

![ಮಾನವ ಮಧ್ಯಸ್ಥಿಕೆ](../../../translated_images/kn/human-in-the-loop.5f0068a678f62f4f.webp)

ಈ ಪರಿಕಲ್ಪನೆಯನ್ನು ಹೇಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ತೋರಿಸಲು Microsoft Agent Framework ಬಳಸಿದ ಕೋಡ್ ತುಣುಕು ಇಲ್ಲಿದೆ:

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

## ಸಮಾರೋಪ

ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಎಚ್ಚರಿಕೆಯ ವಿನ್ಯಾಸ, ದೃಢವಾದ ಭದ್ರತಾ ಕ್ರಮಗಳು ಮತ್ತು ನಿರಂತರ ಪುನರಾವರ್ತನೆ ಅಗತ್ಯ. ರಚನಾತ್ಮಕ ಮೆಟಾ ಪ್ರಾಂಪ್ಟಿಂಗ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ, ಸಂಭಾವ್ಯ ಬೆದರಿಕೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡು, ತಗ್ಗಿಸುವ ತಂತ್ರಗಳನ್ನು ಅನ್ವಯಿಸುವ ಮೂಲಕ, ಸುರಕ್ಷಿತ ಮತ್ತು ಪರಿಣಾಮಕಾರಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಡೆವಲಪರ್‌ಗಳು ರಚಿಸಬಹುದು. ಜೊತೆಗೆ, ಮಾನವ-ಮಧ್ಯಸ್ಥಿಕೆಯ ವಿಧಾನವನ್ನು ಅಳವಡಿಸಿಕೊಳ್ಳುವುದರಿಂದ ಅಪಾಯಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತಾ AI ಏಜೆಂಟ್‌ಗಳು ಬಳಕೆದಾರರ ಅಗತ್ಯಗಳಿಗೆ ಹೊಂದಿಕೊಂಡಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಬಹುದು. AI ವಿಕಸನಗೊಳ್ಳುತ್ತಲೇ ಇರುವಂತೆ, AI ಆಧಾರಿತ ವ್ಯವಸ್ಥೆಗಳಲ್ಲಿ ನಂಬಿಕೆ ಮತ್ತು ವಿಶ್ವಾಸಾರ್ಹತೆಯನ್ನು ಬೆಳೆಸಲು ಭದ್ರತೆ, ಗೌಪ್ಯತೆ ಮತ್ತು ನೈತಿಕ ಪರಿಗಣನೆಗಳ ಬಗ್ಗೆ ಪೂರ್ವಭಾವಿ ನಿಲುವು ಕಾಯ್ದುಕೊಳ್ಳುವುದು ಮುಖ್ಯವಾಗುತ್ತದೆ.

## ಕೋಡ್ ಉದಾಹರಣೆಗಳು

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): ಮೆಟಾ-ಪ್ರಾಂಪ್ಟ್ ಸಿಸ್ಟಮ್-ಸಂದೇಶ ಚೌಕಟ್ಟಿನ ಹಂತ-ಹಂತದ ಪ್ರಾತ್ಯಕ್ಷಿಕೆ.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): ನಂಬಿಕಾರ್ಹ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಕ್ರಿಯೆಗೂ ಮುನ್ನ ಅನುಮೋದನಾ ತಡೆಗಳು, ಅಪಾಯದ ಹಂತೀಕರಣ ಮತ್ತು ಆಡಿಟ್ ಲಾಗಿಂಗ್.

### ನಂಬಿಕಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ ಕುರಿತು ಇನ್ನಷ್ಟು ಪ್ರಶ್ನೆಗಳಿವೆಯೇ?

ಸೇರಿಕೊಳ್ಳಿ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಲು, ಕಚೇರಿ ಸಮಯದ ಅಧಿವೇಶನಗಳಲ್ಲಿ ಭಾಗವಹಿಸಲು ಮತ್ತು ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗಳ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಪಡೆಯಲು.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry ಗಾಗಿ ಜವಾಬ್ದಾರಿಯುತ AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry ನಲ್ಲಿ ಮೌಲ್ಯಮಾಪನ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">ಸುರಕ್ಷತಾ ಸಿಸ್ಟಮ್ ಸಂದೇಶಗಳು</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ಅಪಾಯ ಮೌಲ್ಯಮಾಪನ ಟೆಂಪ್ಲೇಟ್</a>

## ಹಿಂದಿನ ಪಾಠ

[Agentic RAG](../05-agentic-rag/README.md)

## ಮುಂದಿನ ಪಾಠ

[ಯೋಜನಾ ವಿನ್ಯಾಸ ಮಾದರಿ](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->