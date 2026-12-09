# Microsoft Foundry-তে একটি এজেন্ট তৈরি করুন

এই অনুশীলনে, আপনি একটি Microsoft Foundry প্রজেক্টে একটি প্রম্পট এজেন্ট তৈরি করবেন এবং কাল্পনিক ফ্লাইটের তথ্য দিয়ে সেটি পরীক্ষা করবেন। Foundry মডেলের একটি সংস্করণ, নির্দেশাবলি ও টুল সংরক্ষণ করে, এরপর আপনি এজেন্টকে চালু করলে প্রম্পট-এজেন্ট লুপটি চালায়। এই অনুশীলনটি কোনো বাস্তব এয়ারলাইনের সঙ্গে সংযুক্ত হয় না বা ফ্লাইট বুক করে না।

## পূর্বশর্ত

- একটি Azure সাবস্ক্রিপশন এবং একটি ডেপ্লয় করা চ্যাট মডেলসহ Microsoft Foundry প্রজেক্ট।
- প্রজেক্টে **Foundry User** ভূমিকা। সাইন ইন করতে এবং অ্যাক্সেস যাচাই করতে [কোর্স সেটআপ](../00-course-setup/README.md) অনুসরণ করুন।
- আপনার প্রজেক্টের অঞ্চলে উপলভ্য একটি মডেল ডেপ্লয়মেন্ট। মডেল কলের জন্য খরচ হতে পারে।

## একটি প্রম্পট এজেন্ট তৈরি করুন

1. [Microsoft Foundry](https://ai.azure.com) খুলুন এবং আপনার প্রজেক্ট নির্বাচন করুন।
2. প্রজেক্টের হোম পেজে, **Build an agent**-এর অধীনে, **Create an agent** নির্বাচন করুন।
3. একটি অনন্য এজেন্টের নাম লিখুন, যেমন `flight-assistant-demo`।
4. একটি ডেপ্লয় করা মডেল বেছে নিন।
5. এ ধরনের নির্দেশাবলি যোগ করুন:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. এজেন্ট প্লেগ্রাউন্ড খুলতে **Create** নির্বাচন করুন। অনুরোধ করা হলে এজেন্টের সংজ্ঞা পর্যালোচনা করে সংরক্ষণ করুন।

## একাধিক ধাপের কথোপকথন পরীক্ষা করুন

1. জিজ্ঞাসা করুন: `What time does Northstar 204 depart?`
2. একটি পরবর্তী প্রশ্ন জিজ্ঞাসা করুন: `Which cities does it connect?`
3. নিশ্চিত করুন যে এজেন্টটি কাল্পনিক নির্দেশাবলির ভিত্তিতে উত্তর দিচ্ছে এবং একই কথোপকথনে পরবর্তী প্রশ্নটি বুঝতে পারছে।

এজেন্টটির কাছে ফ্লাইটের রিয়েল-টাইম তথ্য নেই। এর উত্তরগুলো নির্দেশনানির্ভর প্রম্পট এজেন্টের আচরণ দেখায়; এগুলো ভ্রমণসংক্রান্ত তথ্য নয়।

## Microsoft Copilot harness প্রিভিউ ব্যবহার করে দেখুন

Microsoft Copilot harness হলো একটি **নতুন প্রম্পট এজেন্টের** জন্য ঐচ্ছিক রানটাইম, আলাদা কোনো এজেন্টের ধরন নয়। পোর্টালে এটি ব্যবহার করে দেখতে, আরেকটি প্রম্পট এজেন্ট তৈরি করুন এবং তৈরির সময় **Use the Microsoft Copilot harness** নির্বাচন করুন। বর্তমান প্রিভিউতে বিদ্যমান কোনো এজেন্টকে এই রানটাইমে পরিবর্তন করা যাবে না।

প্রজেক্টটি একটি সমর্থিত অঞ্চলে থাকতে হবে এবং এতে এমন একটি মডেল থাকতে হবে যা রিজনিং ও টুল কলিং সমর্থন করে। প্রিভিউতে ডিফল্টভাবে বিচ্ছিন্ন ওয়ার্কস্পেস টুল চালু থাকে, যা পরিষেবা ও সংস্থার নীতির অধীন। কাল্পনিক ডেটা দিয়ে পরীক্ষা করুন, [Copilot harness নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)-তে প্রিভিউর সীমাবদ্ধতাগুলো দেখে নিন এবং প্রোডাকশন ওয়ার্কলোডের জন্য এই প্রিভিউ ব্যবহার করবেন না।

SDK পদ্ধতির জন্য, চালানো যায় এমন [প্রম্পট-এজেন্ট harness নমুনা](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) দেখুন। এটি একটি অনন্য নামের এজেন্ট তৈরি করে, এজেন্ট-নির্দিষ্ট Responses এন্ডপয়েন্টের মাধ্যমে সেটিকে চালু করে এবং কথোপকথন ও এজেন্ট মুছে দেয়।

## আপনার নিজের কোডের প্রয়োজন হলে একটি hosted agent বেছে নিন

Hosted agent হলো ভিন্ন একটি ডেপ্লয়মেন্ট পদ্ধতি: আপনি অ্যাপ্লিকেশন কোড ও ফ্রেমওয়ার্ক সরবরাহ করেন, আর Foundry এর ফলে তৈরি হওয়া পরিষেবাটি চালায়। ডেপ্লয়মেন্টের জন্য অতিরিক্ত প্রজেক্ট অনুমতি ও পরিষেবা সেটআপ প্রয়োজন; শুধু একটি প্রম্পট-এজেন্ট সংজ্ঞা বা স্থানীয় `ResponsesHostServer` কোড ডেপ্লয় করে না।

বর্তমান [hosted-agent দ্রুতশুরু নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) এবং এর [Microsoft Agent Framework Responses নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) অনুসরণ করুন। এতে প্রজেক্টের অনুমতি, মডেল ও ট্রেসিংয়ের পূর্বশর্ত, ডেপ্লয়মেন্ট, চালু করা এবং পরিষ্কার করার ধাপগুলো নথিভুক্ত করা হয়েছে। স্থানীয় ফ্রেমওয়ার্ক এজেন্ট ও ডেপ্লয় করা এজেন্টের পার্থক্য জানতে [পাঠ ১৬](../16-deploying-scalable-agents/README.md) দেখুন।

## পরিষ্কার করুন

আপনার তৈরি করা ডেমো এজেন্টটির আর প্রয়োজন না থাকলে শুধু সেটিই মুছে দিন। অন্য পাঠ বা শিক্ষার্থীরা ব্যবহার করলে শেয়ার করা প্রজেক্ট ও মডেল ডেপ্লয়মেন্ট রেখে দিন। SDK harness নমুনাটি স্বয়ংক্রিয়ভাবে তৈরি করা সংস্করণ ও কথোপকথন মুছে দেয়।

## আরও পড়ুন

- [একটি প্রম্পট এজেন্ট তৈরি করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry-তে প্রম্পট এজেন্ট](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [প্রম্পট এজেন্টের সঙ্গে Microsoft Copilot harness ব্যবহার করুন (প্রিভিউ)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [একটি hosted agent ডেপ্লয় করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry-তে ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->