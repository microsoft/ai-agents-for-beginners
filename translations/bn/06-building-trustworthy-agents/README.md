[![বিশ্বস্ত AI এজেন্ট](../../../translated_images/bn/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

# বিশ্বস্ত AI এজেন্ট তৈরি করা

## ভূমিকা

এই পাঠে আলোচনা করা হবে:

- নিরাপদ ও কার্যকর AI এজেন্ট তৈরি ও স্থাপন করার পদ্ধতি
- AI এজেন্ট তৈরির সময় গুরুত্বপূর্ণ নিরাপত্তা বিবেচ্য বিষয়গুলো
- AI এজেন্ট তৈরির সময় ডেটা ও ব্যবহারকারীর গোপনীয়তা বজায় রাখার পদ্ধতি

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর, আপনি জানতে পারবেন কীভাবে:

- AI এজেন্ট তৈরির সময় ঝুঁকি শনাক্ত ও প্রশমিত করতে হয়।
- ডেটা ও অ্যাক্সেস যথাযথভাবে পরিচালিত হচ্ছে তা নিশ্চিত করতে নিরাপত্তা ব্যবস্থা প্রয়োগ করতে হয়।
- ডেটার গোপনীয়তা বজায় রাখে এবং মানসম্পন্ন ব্যবহারকারী অভিজ্ঞতা দেয়—এমন AI এজেন্ট তৈরি করতে হয়।

## নিরাপত্তা

প্রথমে নিরাপদ এজেন্টিক অ্যাপ্লিকেশন তৈরির বিষয়টি দেখা যাক। নিরাপত্তা বলতে বোঝায়, AI এজেন্টটি পরিকল্পনা অনুযায়ী কাজ করছে। এজেন্টিক অ্যাপ্লিকেশনের নির্মাতা হিসেবে, নিরাপত্তা সর্বাধিক করার জন্য আমাদের হাতে বিভিন্ন পদ্ধতি ও সরঞ্জাম রয়েছে:

### সিস্টেম মেসেজের কাঠামো তৈরি করা

আপনি যদি কখনও Large Language Models ব্যবহার করে কোনো AI অ্যাপ্লিকেশন তৈরি করে থাকেন (LLMs), তাহলে আপনি একটি শক্তিশালী সিস্টেম প্রম্পট বা সিস্টেম মেসেজ তৈরির গুরুত্ব জানেন। এই প্রম্পটগুলো LLM কীভাবে ব্যবহারকারী ও ডেটার সঙ্গে যোগাযোগ করবে, তার মেটা-নিয়ম, নির্দেশনা এবং নির্দেশিকাগুলো নির্ধারণ করে।

AI এজেন্টের ক্ষেত্রে সিস্টেম প্রম্পট আরও বেশি গুরুত্বপূর্ণ, কারণ আমাদের পরিকল্পিত কাজগুলো সম্পন্ন করতে AI এজেন্টদের অত্যন্ত সুনির্দিষ্ট নির্দেশনার প্রয়োজন হয়।

পরিসর বাড়ানো যায় এমন সিস্টেম প্রম্পট তৈরি করতে, আমাদের অ্যাপ্লিকেশনে এক বা একাধিক এজেন্ট তৈরির জন্য একটি সিস্টেম মেসেজ কাঠামো ব্যবহার করা যেতে পারে:

![সিস্টেম মেসেজের কাঠামো তৈরি করা](../../../translated_images/bn/system-message-framework.3a97368c92d11d68.webp)

#### ধাপ ১: একটি মেটা সিস্টেম মেসেজ তৈরি করুন 

আমরা যে এজেন্টগুলো তৈরি করব, সেগুলোর সিস্টেম প্রম্পট তৈরি করতে একটি LLM মেটা প্রম্পটটি ব্যবহার করবে। প্রয়োজনে দক্ষতার সঙ্গে একাধিক এজেন্ট তৈরি করার জন্য আমরা এটিকে একটি টেমপ্লেট হিসেবে নকশা করি।

LLM-কে দেওয়ার জন্য একটি মেটা সিস্টেম মেসেজের উদাহরণ এখানে দেওয়া হলো:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ধাপ ২: একটি সাধারণ প্রম্পট তৈরি করুন

পরবর্তী ধাপে AI এজেন্টটির বর্ণনা দেওয়ার জন্য একটি সাধারণ প্রম্পট তৈরি করতে হবে। এতে এজেন্টটির ভূমিকা, এজেন্টটি যে কাজগুলো সম্পন্ন করবে এবং এজেন্টটির অন্যান্য দায়িত্ব অন্তর্ভুক্ত করা উচিত।

একটি উদাহরণ এখানে দেওয়া হলো:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ধাপ ৩: LLM-কে সাধারণ সিস্টেম মেসেজ দিন

এখন আমরা মেটা সিস্টেম মেসেজটিকে সিস্টেম মেসেজ হিসেবে এবং আমাদের সাধারণ সিস্টেম মেসেজটি দিয়ে এই সিস্টেম মেসেজটি আরও উন্নত করতে পারি।

এর ফলে আমাদের AI এজেন্টগুলোকে নির্দেশনা দেওয়ার জন্য আরও ভালোভাবে নকশা করা একটি সিস্টেম মেসেজ তৈরি হবে:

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

#### ধাপ ৪: বারবার পরীক্ষা করে উন্নতি করুন

এই সিস্টেম মেসেজ কাঠামোর সুবিধা হলো, এটি একাধিক এজেন্টের জন্য সিস্টেম মেসেজ তৈরি করা সহজে বাড়াতে এবং সময়ের সঙ্গে সিস্টেম মেসেজগুলো উন্নত করতে সাহায্য করে। আপনার সম্পূর্ণ ব্যবহারের ক্ষেত্রে প্রথমবারেই কার্যকর হবে—এমন সিস্টেম মেসেজ পাওয়া বিরল। সাধারণ সিস্টেম মেসেজে ছোটখাটো পরিবর্তন ও উন্নতি করে এবং সেটিকে সিস্টেমের মাধ্যমে চালিয়ে ফলাফল তুলনা ও মূল্যায়ন করার সুযোগ থাকলে তা কাজে লাগে।

## হুমকি বোঝা

বিশ্বস্ত AI এজেন্ট তৈরি করতে, আপনার AI এজেন্টের ঝুঁকি ও হুমকিগুলো বোঝা এবং প্রশমিত করা জরুরি। AI এজেন্টের বিভিন্ন হুমকির মধ্যে কয়েকটি এবং সেগুলোর জন্য আরও ভালোভাবে পরিকল্পনা ও প্রস্তুতি নেওয়ার উপায় দেখা যাক।

![হুমকি বোঝা](../../../translated_images/bn/understanding-threats.89edeada8a97fc0f.webp)

### কাজ ও নির্দেশনা

**বিবরণ:** আক্রমণকারীরা প্রম্পট বা ইনপুটে কারসাজির মাধ্যমে AI এজেন্টের নির্দেশনা বা লক্ষ্য পরিবর্তন করার চেষ্টা করে।

**প্রশমন**: AI এজেন্টের প্রক্রিয়াকরণের আগে সম্ভাব্য বিপজ্জনক প্রম্পট শনাক্ত করতে যাচাইকরণ পরীক্ষা ও ইনপুট ফিল্টার ব্যবহার করুন। যেহেতু এ ধরনের আক্রমণে সাধারণত এজেন্টের সঙ্গে ঘন ঘন যোগাযোগের প্রয়োজন হয়, তাই কথোপকথনে পালার সংখ্যা সীমিত করাও এ ধরনের আক্রমণ ঠেকানোর একটি উপায়।

### গুরুত্বপূর্ণ সিস্টেমে অ্যাক্সেস

**বিবরণ**: কোনো AI এজেন্টের সংবেদনশীল ডেটা সংরক্ষণকারী সিস্টেম ও পরিষেবাগুলোতে অ্যাক্সেস থাকলে, আক্রমণকারীরা এজেন্ট ও এসব পরিষেবার মধ্যকার যোগাযোগে অনুপ্রবেশ করতে পারে। এগুলো সরাসরি আক্রমণ হতে পারে, অথবা এজেন্টের মাধ্যমে এসব সিস্টেম সম্পর্কে তথ্য পাওয়ার পরোক্ষ প্রচেষ্টা হতে পারে।

**প্রশমন**: এ ধরনের আক্রমণ ঠেকাতে AI এজেন্টদের কেবল প্রয়োজনীয় সিস্টেমগুলোতেই অ্যাক্সেস থাকা উচিত। এজেন্ট ও সিস্টেমের মধ্যে যোগাযোগও সুরক্ষিত হওয়া উচিত। প্রমাণীকরণ ও অ্যাক্সেস নিয়ন্ত্রণ প্রয়োগ করাও এই তথ্য সুরক্ষিত রাখার আরেকটি উপায়।

### রিসোর্স ও পরিষেবার ওপর অতিরিক্ত চাপ

**বিবরণ:** কাজ সম্পন্ন করতে AI এজেন্ট বিভিন্ন সরঞ্জাম ও পরিষেবা ব্যবহার করতে পারে। AI এজেন্টের মাধ্যমে বিপুল সংখ্যক অনুরোধ পাঠিয়ে আক্রমণকারীরা এসব পরিষেবায় আক্রমণ করতে পারে, যার ফলে সিস্টেম বিকল হতে পারে বা খরচ বেড়ে যেতে পারে।

**প্রশমন:** একটি পরিষেবায় AI এজেন্ট কতগুলো অনুরোধ পাঠাতে পারবে, তা সীমিত করার নীতি প্রয়োগ করুন। কথোপকথনের পালা এবং আপনার AI এজেন্টে পাঠানো অনুরোধের সংখ্যা সীমিত করাও এ ধরনের আক্রমণ ঠেকানোর আরেকটি উপায়।

### জ্ঞানভান্ডারে বিষপ্রয়োগ

**বিবরণ:** এই ধরনের আক্রমণ সরাসরি AI এজেন্টকে লক্ষ্য করে না; বরং এজেন্ট যে জ্ঞানভান্ডার ও অন্যান্য পরিষেবা ব্যবহার করবে, সেগুলোকে লক্ষ্য করে। এতে AI এজেন্টের কাজ সম্পন্ন করতে ব্যবহৃত ডেটা বা তথ্যে কারসাজি করা হতে পারে, যার ফলে ব্যবহারকারী পক্ষপাতদুষ্ট বা অনভিপ্রেত উত্তর পেতে পারেন।

**প্রশমন:** AI এজেন্ট তার কর্মপ্রবাহে যে ডেটা ব্যবহার করবে, তা নিয়মিত যাচাই করুন। এ ধরনের আক্রমণ এড়াতে নিশ্চিত করুন যে এই ডেটায় অ্যাক্সেস সুরক্ষিত এবং কেবল বিশ্বস্ত ব্যক্তিরাই তা পরিবর্তন করতে পারেন।

### ক্রমবর্ধমান ত্রুটি

**বিবরণ:** কাজ সম্পন্ন করতে AI এজেন্ট বিভিন্ন সরঞ্জাম ও পরিষেবা ব্যবহার করে। আক্রমণকারীদের ঘটানো ত্রুটির কারণে AI এজেন্টের সঙ্গে সংযুক্ত অন্যান্য সিস্টেম বিকল হতে পারে। ফলে আক্রমণ আরও ব্যাপক হয়ে উঠতে পারে এবং এর সমস্যা নির্ণয় করা কঠিন হতে পারে।

**প্রশমন**: এটি এড়ানোর একটি উপায় হলো AI এজেন্টকে সীমিত পরিবেশে কাজ করানো, যেমন Docker কন্টেইনারে কাজ সম্পন্ন করানো, যাতে সরাসরি সিস্টেমে আক্রমণ ঠেকানো যায়। কোনো সিস্টেম ত্রুটি জানালে বিকল্প ব্যবস্থা এবং পুনরায় চেষ্টা করার যুক্তি তৈরি করাও বড় ধরনের সিস্টেম ব্যর্থতা ঠেকানোর আরেকটি উপায়।

## প্রক্রিয়ায় মানুষকে অন্তর্ভুক্ত করা

বিশ্বস্ত AI এজেন্ট সিস্টেম তৈরির আরেকটি কার্যকর উপায় হলো প্রক্রিয়ায় মানুষকে অন্তর্ভুক্ত করা। এর ফলে এমন একটি কর্মপ্রবাহ তৈরি হয়, যেখানে চলমান অবস্থায় ব্যবহারকারীরা এজেন্টকে প্রতিক্রিয়া জানাতে পারেন। অনুমোদন দিয়ে বা চলমান প্রক্রিয়া বন্ধ করে ব্যবহারকারীরা মূলত একটি বহু-এজেন্ট সিস্টেমে এজেন্টের ভূমিকা পালন করেন।

![প্রক্রিয়ায় মানুষকে অন্তর্ভুক্ত করা](../../../translated_images/bn/human-in-the-loop.5f0068a678f62f4f.webp)

এই ধারণাটি কীভাবে বাস্তবায়িত হয় তা দেখাতে Microsoft Agent Framework ব্যবহার করে একটি কোড স্নিপেট এখানে দেওয়া হলো:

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

## উপসংহার

বিশ্বস্ত AI এজেন্ট তৈরি করতে সতর্ক নকশা, শক্তিশালী নিরাপত্তা ব্যবস্থা এবং ধারাবাহিক পুনরাবৃত্তির প্রয়োজন। কাঠামোবদ্ধ মেটা-প্রম্পটিং সিস্টেম বাস্তবায়ন, সম্ভাব্য হুমকি বোঝা এবং প্রশমন কৌশল প্রয়োগের মাধ্যমে ডেভেলপাররা নিরাপদ ও কার্যকর AI এজেন্ট তৈরি করতে পারেন। পাশাপাশি, প্রক্রিয়ায় মানুষকে অন্তর্ভুক্ত করার পদ্ধতি নিশ্চিত করে যে AI এজেন্টগুলো ঝুঁকি কমিয়ে ব্যবহারকারীর প্রয়োজনের সঙ্গে সামঞ্জস্যপূর্ণ থাকে। AI-এর বিবর্তন অব্যাহত থাকায়, AI-চালিত সিস্টেমে আস্থা ও নির্ভরযোগ্যতা গড়ে তুলতে নিরাপত্তা, গোপনীয়তা এবং নৈতিক বিবেচনার বিষয়ে আগাম সতর্ক অবস্থান বজায় রাখা গুরুত্বপূর্ণ হবে।

## কোডের নমুনা

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): মেটা-প্রম্পট সিস্টেম-মেসেজ কাঠামোর ধাপে ধাপে প্রদর্শনী।
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): বিশ্বস্ত এজেন্টের জন্য কাজের আগে অনুমোদনের ধাপ, ঝুঁকির স্তর নির্ধারণ এবং অডিট লগিং।

### বিশ্বস্ত AI এজেন্ট তৈরি সম্পর্কে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং AI এজেন্ট-সংক্রান্ত প্রশ্নের উত্তর পেতে।

## অতিরিক্ত রিসোর্স

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry-এর জন্য দায়িত্বশীল AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry-তে মূল্যায়ন ও পর্যবেক্ষণযোগ্যতা</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">নিরাপত্তা-সংক্রান্ত সিস্টেম মেসেজ</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ঝুঁকি মূল্যায়ন টেমপ্লেট</a>

## আগের পাঠ

[Agentic RAG](../05-agentic-rag/README.md)

## পরের পাঠ

[পরিকল্পনা নকশার প্যাটার্ন](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->