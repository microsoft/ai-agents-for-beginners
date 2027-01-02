# Microsoft Foundry-তে একটি এজেন্ট তৈরি করুন

এই অনুশীলনে, আপনি একটি Microsoft Foundry প্রকল্পে একটি প্রম্পট এজেন্ট তৈরি করবেন এবং কাল্পনিক ফ্লাইটের তথ্য দিয়ে সেটি পরীক্ষা করবেন। Foundry মডেল, নির্দেশাবলি ও টুলের একটি সংস্করণ সংরক্ষণ করে, তারপর আপনি এজেন্ট চালু করলে প্রম্পট-এজেন্ট লুপ চালায়। এই অনুশীলনটি কোনো বাস্তব বিমান সংস্থার সঙ্গে সংযোগ করে না বা ফ্লাইট বুক করে না।

## পূর্বশর্ত

- একটি Azure সাবস্ক্রিপশন এবং স্থাপন করা চ্যাট মডেলসহ একটি Microsoft Foundry প্রকল্প।
- প্রকল্পে **Foundry ব্যবহারকারী** ভূমিকা। সাইন ইন করতে এবং অ্যাক্সেস যাচাই করতে [কোর্স সেটআপ](../00-course-setup/README.md) অনুসরণ করুন।
- আপনার প্রকল্পের অঞ্চলে উপলভ্য একটি মডেল স্থাপন। মডেল কলের জন্য চার্জ হতে পারে।

## একটি প্রম্পট এজেন্ট তৈরি করুন

1. খুলুন [Microsoft Foundry](https://ai.azure.com) এবং আপনার প্রকল্প নির্বাচন করুন।
2. প্রকল্পের হোম পৃষ্ঠায়, **একটি এজেন্ট তৈরি করুন**, এর অধীনে নির্বাচন করুন **একটি এজেন্ট তৈরি করুন**.
3. একটি অনন্য এজেন্টের নাম লিখুন, যেমন `flight-assistant-demo`.
4. স্থাপন করা একটি মডেল বেছে নিন।
5. এ ধরনের নির্দেশাবলি যোগ করুন:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. নির্বাচন করুন **তৈরি করুন** এজেন্ট প্লেগ্রাউন্ড খুলতে। অনুরোধ করা হলে এজেন্টের সংজ্ঞা পর্যালোচনা করে সংরক্ষণ করুন।

## একাধিক ধাপের কথোপকথন পরীক্ষা করুন

1. জিজ্ঞাসা করুন: `What time does Northstar 204 depart?`
2. অনুসরণী প্রশ্ন করুন: `Which cities does it connect?`
3. নিশ্চিত করুন যে এজেন্ট কাল্পনিক নির্দেশাবলি থেকে উত্তর দেয় এবং একই কথোপকথনে অনুসরণী প্রশ্নটি বোঝে।

এজেন্টের কাছে ফ্লাইটের রিয়েল-টাইম তথ্য নেই। এর উত্তরগুলো নির্দেশনাভিত্তিক প্রম্পট এজেন্টের আচরণ দেখায়; এগুলো ভ্রমণসংক্রান্ত তথ্য নয়।

## Microsoft Copilot harness প্রিভিউ ব্যবহার করে দেখুন

Microsoft Copilot harness হলো একটি **নতুন প্রম্পট এজেন্টের**, জন্য ঐচ্ছিক রানটাইম, আলাদা কোনো এজেন্টের ধরন নয়। পোর্টালে এটি ব্যবহার করে দেখতে, আরেকটি প্রম্পট এজেন্ট তৈরি করুন এবং নির্বাচন করুন **Microsoft Copilot harness ব্যবহার করুন** তৈরির সময়। বর্তমান প্রিভিউতে বিদ্যমান কোনো এজেন্টকে এই রানটাইমে পরিবর্তন করা যায় না।

প্রকল্পটি একটি সমর্থিত অঞ্চলে থাকতে হবে এবং এতে এমন একটি মডেল থাকতে হবে যা রিজনিং ও টুল কল সমর্থন করে। পরিষেবা ও প্রতিষ্ঠানের নীতির অধীন, প্রিভিউতে ডিফল্টভাবে বিচ্ছিন্ন ওয়ার্কস্পেস টুল সক্রিয় থাকে। কাল্পনিক তথ্য দিয়ে পরীক্ষা করুন, [Copilot harness নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)এ প্রিভিউয়ের সীমাবদ্ধতা দেখুন এবং উৎপাদনমূলক কাজের জন্য এই প্রিভিউ ব্যবহার করবেন না।

SDK পদ্ধতির জন্য, চালানো যায় এমন [প্রম্পট-এজেন্ট harness নমুনা](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)দেখুন। এটি অনন্য নামের একটি এজেন্ট তৈরি করে, এজেন্ট-নির্দিষ্ট Responses এন্ডপয়েন্টের মাধ্যমে সেটি চালায় এবং কথোপকথন ও এজেন্ট মুছে দেয়।

## নিজের কোডের প্রয়োজন হলে একটি হোস্টেড এজেন্ট বেছে নিন

হোস্টেড এজেন্ট হলো ভিন্ন একটি স্থাপন-পদ্ধতি: আপনি অ্যাপ্লিকেশনের কোড ও ফ্রেমওয়ার্ক দেন, আর Foundry তা থেকে তৈরি পরিষেবাটি চালায়। স্থাপনের জন্য প্রকল্পে অতিরিক্ত অনুমতি ও পরিষেবা সেটআপ প্রয়োজন; শুধু একটি প্রম্পট-এজেন্ট সংজ্ঞা বা স্থানীয় `ResponsesHostServer` কোড স্থাপন করে না।

বর্তমান [হোস্টেড-এজেন্ট দ্রুতশুরু নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) এবং এর [Microsoft Agent Framework Responses নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)অনুসরণ করুন। এতে প্রকল্পের অনুমতি, মডেল ও ট্রেসিংয়ের পূর্বশর্ত, স্থাপন, চালনা এবং পরিষ্কার করার ধাপ বর্ণনা করা হয়েছে। স্থানীয় ফ্রেমওয়ার্ক এজেন্ট ও স্থাপন করা এজেন্টের পার্থক্য জানতে দেখুন [পাঠ ১৬](../16-deploying-scalable-agents/README.md).

## পরিষ্কার করুন

আর প্রয়োজন না হলে আপনার তৈরি করা ডেমো এজেন্টটিই শুধু মুছুন। অন্য পাঠ বা শিক্ষার্থীরা ব্যবহার করলে শেয়ার করা প্রকল্প ও মডেল স্থাপন রেখে দিন। SDK harness নমুনাটি স্বয়ংক্রিয়ভাবে তৈরি করা সংস্করণ ও কথোপকথন মুছে দেয়।

## আরও পড়ুন

- [একটি প্রম্পট এজেন্ট তৈরি করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry-তে প্রম্পট এজেন্ট](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [প্রম্পট এজেন্টের সঙ্গে Microsoft Copilot harness ব্যবহার করুন (প্রিভিউ)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [একটি হোস্টেড এজেন্ট স্থাপন করুন](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->