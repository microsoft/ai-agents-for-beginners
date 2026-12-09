[![বহু-এজেন্ট নকশা](../../../translated_images/bn/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_
# AI এজেন্টে মেটাকগনিশন

## ভূমিকা

[Python notebook](./code_samples/09-python-agent-framework.ipynb) আপনার CLI সাইন-ইন ব্যবহার করে একটি Foundry প্রজেক্টে চলে। [কোর্স সেটআপ](../00-course-setup/README.md#verify-your-setup) অনুসরণ করুন; নিচে আলাদা একটি উদাহরণে দেখানো API key-টি নোটবুকের জন্য প্রয়োজন নেই।

AI এজেন্টে মেটাকগনিশনবিষয়ক পাঠে স্বাগতম! এই অধ্যায়টি তাদের জন্য তৈরি করা হয়েছে, যারা নতুন এবং AI এজেন্ট কীভাবে নিজেদের চিন্তাপ্রক্রিয়া নিয়ে ভাবতে পারে, সে বিষয়ে কৌতূহলী। এই পাঠের শেষে আপনি গুরুত্বপূর্ণ ধারণাগুলো বুঝতে পারবেন এবং AI এজেন্টের নকশায় মেটাকগনিশন প্রয়োগের জন্য ব্যবহারিক উদাহরণ পাবেন।

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর, আপনি পারবেন:

1. এজেন্টের সংজ্ঞায় রিজনিং লুপের প্রভাব বুঝতে।
2. স্ব-সংশোধনকারী এজেন্টকে সহায়তা করার জন্য পরিকল্পনা ও মূল্যায়নের কৌশল ব্যবহার করতে।
3. কাজ সম্পন্ন করার জন্য কোড পরিবর্তন করতে সক্ষম নিজস্ব এজেন্ট তৈরি করতে।

## মেটাকগনিশনের পরিচিতি

মেটাকগনিশন বলতে উচ্চতর জ্ঞানীয় প্রক্রিয়াগুলোকে বোঝায়, যার মধ্যে নিজের চিন্তা নিয়ে ভাবনাও অন্তর্ভুক্ত। AI এজেন্টের ক্ষেত্রে এর অর্থ হলো, আত্মসচেতনতা ও অতীত অভিজ্ঞতার ভিত্তিতে নিজেদের কাজ মূল্যায়ন ও সমন্বয় করতে পারা। মেটাকগনিশন, বা "চিন্তা নিয়ে চিন্তা করা", এজেন্টিক AI সিস্টেমের বিকাশের একটি গুরুত্বপূর্ণ ধারণা। এর মধ্যে রয়েছে AI সিস্টেমের নিজেদের অভ্যন্তরীণ প্রক্রিয়া সম্পর্কে সচেতন থাকা এবং সেই অনুযায়ী নিজেদের আচরণ পর্যবেক্ষণ, নিয়ন্ত্রণ ও মানিয়ে নেওয়ার ক্ষমতা। ঠিক যেমন আমরা পরিস্থিতি বুঝতে বা কোনো সমস্যা দেখতে গিয়ে করি। এই আত্মসচেতনতা AI সিস্টেমকে আরও ভালো সিদ্ধান্ত নিতে, ভুল শনাক্ত করতে এবং সময়ের সঙ্গে নিজেদের কর্মদক্ষতা উন্নত করতে সাহায্য করতে পারে—আবারও টিউরিং টেস্ট এবং AI মানুষের নিয়ন্ত্রণ নিয়ে নেবে কি না, সেই বিতর্কের প্রসঙ্গ সামনে আনে।

এজেন্টিক AI সিস্টেমের প্রেক্ষাপটে মেটাকগনিশন বেশ কিছু চ্যালেঞ্জ মোকাবিলায় সাহায্য করতে পারে, যেমন:
- স্বচ্ছতা: AI সিস্টেম যাতে তাদের যুক্তি ও সিদ্ধান্ত ব্যাখ্যা করতে পারে তা নিশ্চিত করা।
- রিজনিং: তথ্য একত্রিত করে যুক্তিসংগত সিদ্ধান্ত নেওয়ার AI সিস্টেমের সক্ষমতা বাড়ানো।
- অভিযোজন: AI সিস্টেমকে নতুন পরিবেশ ও পরিবর্তিত পরিস্থিতির সঙ্গে খাপ খাইয়ে নিতে দেওয়া।
- উপলব্ধি: পরিবেশ থেকে পাওয়া তথ্য শনাক্ত ও ব্যাখ্যা করার ক্ষেত্রে AI সিস্টেমের নির্ভুলতা উন্নত করা।

### মেটাকগনিশন কী?

মেটাকগনিশন, বা "চিন্তা নিয়ে চিন্তা করা", একটি উচ্চতর জ্ঞানীয় প্রক্রিয়া, যার মধ্যে নিজের জ্ঞানীয় প্রক্রিয়া সম্পর্কে আত্মসচেতনতা ও স্ব-নিয়ন্ত্রণ অন্তর্ভুক্ত। AI-এর ক্ষেত্রে, মেটাকগনিশন এজেন্টকে তাদের কৌশল ও কাজ মূল্যায়ন এবং মানিয়ে নিতে সক্ষম করে, যার ফলে সমস্যা সমাধান ও সিদ্ধান্ত গ্রহণের সক্ষমতা উন্নত হয়। মেটাকগনিশন বুঝলে আপনি এমন AI এজেন্ট নকশা করতে পারবেন, যারা শুধু বেশি বুদ্ধিমানই নয়, আরও অভিযোজনক্ষম ও দক্ষও। প্রকৃত মেটাকগনিশনে, AI-কে নিজের রিজনিং নিয়ে স্পষ্টভাবে যুক্তি করতে দেখা যাবে।

উদাহরণ: “আমি সস্তা ফ্লাইটগুলোকে অগ্রাধিকার দিয়েছি কারণ… সরাসরি ফ্লাইটগুলো হয়তো বাদ পড়েছে, তাই আবার যাচাই করে দেখি।”
এটি কীভাবে বা কেন একটি নির্দিষ্ট পথ বেছে নিয়েছে, তার হিসাব রাখা।
- উল্লেখ করা যে গতবারের ব্যবহারকারীর পছন্দের ওপর অতিরিক্ত নির্ভর করার কারণে ভুল হয়েছে, ফলে শুধু চূড়ান্ত সুপারিশ নয়, সিদ্ধান্ত গ্রহণের কৌশলও বদলে নেওয়া।
- “ব্যবহারকারী যখনই ‘খুব ভিড়’ বলেন, তখন শুধু কিছু আকর্ষণীয় স্থান বাদ দিলেই হবে না; ‘জনপ্রিয়তা’ অনুযায়ী সব সময় ক্রম সাজালে ‘শীর্ষ আকর্ষণীয় স্থান’ বেছে নেওয়ার আমার পদ্ধতিটিও যে ত্রুটিপূর্ণ, তা নিয়েও ভাবতে হবে”—এ ধরনের ধরন শনাক্ত করা।

### AI এজেন্টে মেটাকগনিশনের গুরুত্ব

কয়েকটি কারণে AI এজেন্ট নকশায় মেটাকগনিশন গুরুত্বপূর্ণ ভূমিকা পালন করে:

![মেটাকগনিশনের গুরুত্ব](../../../translated_images/bn/importance-of-metacognition.b381afe9aae352f7.webp)

- আত্ম-পর্যালোচনা: এজেন্ট নিজেদের কর্মদক্ষতা মূল্যায়ন করতে পারে এবং উন্নতির ক্ষেত্র শনাক্ত করতে পারে।
- অভিযোজনক্ষমতা: এজেন্ট অতীত অভিজ্ঞতা ও পরিবর্তিত পরিবেশের ভিত্তিতে নিজেদের কৌশল বদলাতে পারে।
- ত্রুটি সংশোধন: এজেন্ট স্বয়ংক্রিয়ভাবে ত্রুটি শনাক্ত ও সংশোধন করতে পারে, যার ফলে ফলাফল আরও নির্ভুল হয়।
- সম্পদ ব্যবস্থাপনা: এজেন্ট নিজেদের কাজের পরিকল্পনা ও মূল্যায়ন করে সময় ও গণনাশক্তির মতো সম্পদের ব্যবহার অনুকূল করতে পারে।

## একটি AI এজেন্টের উপাদান

মেটাকগনিটিভ প্রক্রিয়া নিয়ে আলোচনায় যাওয়ার আগে, AI এজেন্টের মৌলিক উপাদানগুলো বোঝা জরুরি। একটি AI এজেন্টে সাধারণত থাকে:

- ব্যক্তিত্ব: এজেন্টের ব্যক্তিত্ব ও বৈশিষ্ট্য, যা ব্যবহারকারীদের সঙ্গে এর মিথস্ক্রিয়ার ধরন নির্ধারণ করে।
- টুল: এজেন্ট যে সক্ষমতা ও কাজগুলো সম্পাদন করতে পারে।
- দক্ষতা: এজেন্টের জ্ঞান ও বিশেষজ্ঞতা।

এই উপাদানগুলো একসঙ্গে কাজ করে একটি "বিশেষজ্ঞতার একক" তৈরি করে, যা নির্দিষ্ট কাজ সম্পাদন করতে পারে।

**উদাহরণ**:
এমন একটি ট্রাভেল এজেন্ট সেবার কথা বিবেচনা করুন, যা শুধু আপনার ছুটির পরিকল্পনাই করে না, বরং বাস্তব সময়ের তথ্য ও অতীতের গ্রাহক-ভ্রমণের অভিজ্ঞতার ভিত্তিতে নিজের পথও সমন্বয় করে।

### উদাহরণ: ট্রাভেল এজেন্ট সেবায় মেটাকগনিশন

কল্পনা করুন, আপনি AI-চালিত একটি ট্রাভেল এজেন্ট সেবা নকশা করছেন। এই এজেন্ট, "Travel Agent", ব্যবহারকারীদের ছুটির পরিকল্পনা করতে সাহায্য করে। মেটাকগনিশন যুক্ত করতে হলে, Travel Agents-কে আত্মসচেতনতা ও অতীত অভিজ্ঞতার ভিত্তিতে নিজের কাজ মূল্যায়ন ও সমন্বয় করতে হবে। মেটাকগনিশন কীভাবে ভূমিকা রাখতে পারে, তা নিচে দেখুন:

#### বর্তমান কাজ

বর্তমান কাজ হলো একজন ব্যবহারকারীকে প্যারিস ভ্রমণের পরিকল্পনা করতে সাহায্য করা।

#### কাজটি সম্পন্ন করার ধাপ

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**: ব্যবহারকারীর ভ্রমণের তারিখ, বাজেট, আগ্রহ (যেমন, জাদুঘর, খাবার, কেনাকাটা) এবং বিশেষ কোনো প্রয়োজন আছে কি না, তা জিজ্ঞাসা করুন।
2. **তথ্য সংগ্রহ**: ব্যবহারকারীর পছন্দের সঙ্গে মেলে এমন ফ্লাইটের বিকল্প, থাকার ব্যবস্থা, দর্শনীয় স্থান এবং রেস্তোরাঁ খুঁজুন।
3. **সুপারিশ তৈরি**: ফ্লাইটের বিবরণ, হোটেল বুকিং এবং প্রস্তাবিত কার্যকলাপসহ ব্যক্তিগত পছন্দ অনুযায়ী ভ্রমণসূচি দিন।
4. **প্রতিক্রিয়ার ভিত্তিতে সমন্বয়**: সুপারিশগুলো সম্পর্কে ব্যবহারকারীর মতামত নিন এবং প্রয়োজনীয় সমন্বয় করুন।

#### প্রয়োজনীয় সম্পদ

- ফ্লাইট ও হোটেল বুকিং ডেটাবেসে প্রবেশাধিকার।
- প্যারিসের দর্শনীয় স্থান ও রেস্তোরাঁ সম্পর্কে তথ্য।
- আগের মিথস্ক্রিয়া থেকে পাওয়া ব্যবহারকারীর মতামতের তথ্য।

#### অভিজ্ঞতা ও আত্ম-পর্যালোচনা

Travel Agent নিজের কর্মদক্ষতা মূল্যায়ন করতে এবং অতীত অভিজ্ঞতা থেকে শিখতে মেটাকগনিশন ব্যবহার করে। যেমন:

1. **ব্যবহারকারীর মতামত বিশ্লেষণ**: কোন সুপারিশগুলো ব্যবহারকারীরা পছন্দ করেছেন আর কোনগুলো করেননি, তা নির্ধারণ করতে Travel Agent তাদের মতামত পর্যালোচনা করে। সে অনুযায়ী ভবিষ্যতের পরামর্শ সমন্বয় করে।
2. **অভিযোজনক্ষমতা**: কোনো ব্যবহারকারী আগে ভিড়যুক্ত জায়গা অপছন্দ করার কথা জানালে, ভবিষ্যতে Travel Agent ব্যস্ত সময়ে জনপ্রিয় পর্যটনস্থল সুপারিশ করা এড়িয়ে যাবে।
3. **ত্রুটি সংশোধন**: অতীতের কোনো বুকিংয়ে Travel Agent ভুল করলে—যেমন, পুরোপুরি বুক হয়ে যাওয়া একটি হোটেল সুপারিশ করলে—সুপারিশ দেওয়ার আগে আরও সতর্কভাবে প্রাপ্যতা যাচাই করতে শিখবে।

#### ব্যবহারিক ডেভেলপার উদাহরণ

মেটাকগনিশন যুক্ত করলে Travel Agents-এর কোড কেমন হতে পারে, তার একটি সরলীকৃত উদাহরণ নিচে দেওয়া হলো:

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

#### মেটাকগনিশন কেন গুরুত্বপূর্ণ

- **আত্ম-পর্যালোচনা**: এজেন্ট নিজেদের কর্মদক্ষতা বিশ্লেষণ করতে এবং উন্নতির ক্ষেত্র শনাক্ত করতে পারে।
- **অভিযোজনক্ষমতা**: এজেন্ট মতামত ও পরিবর্তিত পরিস্থিতির ভিত্তিতে কৌশল বদলাতে পারে।
- **ত্রুটি সংশোধন**: এজেন্ট স্বয়ংক্রিয়ভাবে ভুল শনাক্ত ও সংশোধন করতে পারে।
- **সম্পদ ব্যবস্থাপনা**: এজেন্ট সময় ও গণনাশক্তির মতো সম্পদের ব্যবহার অনুকূল করতে পারে।

মেটাকগনিশন যুক্ত করার মাধ্যমে Travel Agent আরও ব্যক্তিগত পছন্দ অনুযায়ী ও নির্ভুল ভ্রমণ সুপারিশ দিতে পারে, যা সামগ্রিক ব্যবহারকারীর অভিজ্ঞতা উন্নত করে।

---

## 2. এজেন্টে পরিকল্পনা

পরিকল্পনা AI এজেন্টের আচরণের একটি গুরুত্বপূর্ণ উপাদান। এর মধ্যে একটি লক্ষ্য অর্জনের জন্য প্রয়োজনীয় ধাপগুলো নির্ধারণ করা হয়, যেখানে বর্তমান অবস্থা, সম্পদ এবং সম্ভাব্য বাধাগুলো বিবেচনা করা হয়।

### পরিকল্পনার উপাদান

- **বর্তমান কাজ**: কাজটি স্পষ্টভাবে নির্ধারণ করুন।
- **কাজটি সম্পন্ন করার ধাপ**: কাজটিকে পরিচালনাযোগ্য ধাপে ভাগ করুন।
- **প্রয়োজনীয় সম্পদ**: দরকারি সম্পদ শনাক্ত করুন।
- **অভিজ্ঞতা**: পরিকল্পনায় অতীত অভিজ্ঞতা কাজে লাগান।

**উদাহরণ**:
ব্যবহারকারীকে কার্যকরভাবে ভ্রমণের পরিকল্পনা করতে সাহায্য করার জন্য Travel Agent-কে যে ধাপগুলো নিতে হবে, সেগুলো নিচে দেওয়া হলো:

### Travel Agent-এর ধাপসমূহ

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**
   - ব্যবহারকারীর ভ্রমণের তারিখ, বাজেট, আগ্রহ এবং বিশেষ কোনো প্রয়োজন আছে কি না, সে সম্পর্কে বিস্তারিত জিজ্ঞাসা করুন।
   - উদাহরণ: "আপনি কখন ভ্রমণের পরিকল্পনা করছেন?" "আপনার বাজেটের সীমা কত?" "ছুটিতে আপনি কী কী করতে পছন্দ করেন?"

2. **তথ্য সংগ্রহ**
   - ব্যবহারকারীর পছন্দের ভিত্তিতে প্রাসঙ্গিক ভ্রমণের বিকল্প খুঁজুন।
   - **ফ্লাইট**: ব্যবহারকারীর বাজেট ও পছন্দের ভ্রমণ-তারিখের মধ্যে উপলভ্য ফ্লাইট খুঁজুন।
   - **থাকার ব্যবস্থা**: অবস্থান, দাম ও সুযোগ-সুবিধার বিষয়ে ব্যবহারকারীর পছন্দের সঙ্গে মেলে এমন হোটেল বা ভাড়ার আবাসন খুঁজুন।
   - **দর্শনীয় স্থান ও রেস্তোরাঁ**: ব্যবহারকারীর আগ্রহের সঙ্গে মেলে এমন জনপ্রিয় দর্শনীয় স্থান, কার্যকলাপ ও খাবারের বিকল্প শনাক্ত করুন।

3. **সুপারিশ তৈরি**
   - সংগৃহীত তথ্য একত্র করে ব্যক্তিগত পছন্দ অনুযায়ী ভ্রমণসূচি তৈরি করুন।
   - ফ্লাইটের বিকল্প, হোটেল বুকিং এবং প্রস্তাবিত কার্যকলাপের মতো বিবরণ দিন এবং সুপারিশগুলো ব্যবহারকারীর পছন্দ অনুযায়ী সাজানো হয়েছে তা নিশ্চিত করুন।

4. **ব্যবহারকারীর কাছে ভ্রমণসূচি উপস্থাপন**
   - পর্যালোচনার জন্য প্রস্তাবিত ভ্রমণসূচিটি ব্যবহারকারীর সঙ্গে শেয়ার করুন।
   - উদাহরণ: "প্যারিস ভ্রমণের জন্য একটি প্রস্তাবিত ভ্রমণসূচি এখানে দেওয়া হলো। এতে ফ্লাইটের বিবরণ, হোটেল বুকিং এবং প্রস্তাবিত কার্যকলাপ ও রেস্তোরাঁর তালিকা আছে। আপনার মতামত জানাবেন!"

5. **মতামত সংগ্রহ**
   - প্রস্তাবিত ভ্রমণসূচি সম্পর্কে ব্যবহারকারীর মতামত জিজ্ঞাসা করুন।
   - উদাহরণ: "ফ্লাইটের বিকল্পগুলো কি আপনার পছন্দ হয়েছে?" "হোটেলটি কি আপনার প্রয়োজনের সঙ্গে মানানসই?" "আপনি কি কোনো কার্যকলাপ যোগ করতে বা বাদ দিতে চান?"

6. **মতামতের ভিত্তিতে সমন্বয়**
   - ব্যবহারকারীর মতামতের ভিত্তিতে ভ্রমণসূচি সংশোধন করুন।
   - ব্যবহারকারীর পছন্দের সঙ্গে আরও ভালোভাবে মেলাতে ফ্লাইট, থাকার ব্যবস্থা এবং কার্যকলাপের সুপারিশে প্রয়োজনীয় পরিবর্তন করুন।

7. **চূড়ান্ত নিশ্চিতকরণ**
   - চূড়ান্ত নিশ্চিতকরণের জন্য হালনাগাদ ভ্রমণসূচিটি ব্যবহারকারীর কাছে উপস্থাপন করুন।
   - উদাহরণ: "আপনার মতামতের ভিত্তিতে আমি সমন্বয়গুলো করেছি। হালনাগাদ ভ্রমণসূচিটি এখানে দেওয়া হলো। সবকিছু কি আপনার ঠিক মনে হচ্ছে?"

8. **বুকিং ও সংরক্ষণ নিশ্চিতকরণ**
   - ব্যবহারকারী ভ্রমণসূচি অনুমোদন করলে, ফ্লাইট, থাকার ব্যবস্থা এবং আগে থেকে পরিকল্পিত কার্যকলাপ বুক করার প্রক্রিয়া শুরু করুন।
   - ব্যবহারকারীকে নিশ্চিতকরণের বিবরণ পাঠান।

9. **চলমান সহায়তা প্রদান**
   - ভ্রমণের আগে ও চলাকালে যেকোনো পরিবর্তন বা অতিরিক্ত অনুরোধে ব্যবহারকারীকে সহায়তা করার জন্য উপলভ্য থাকুন।
   - উদাহরণ: "ভ্রমণের সময় আরও কোনো সহায়তার প্রয়োজন হলে, যেকোনো সময় নির্দ্বিধায় আমার সঙ্গে যোগাযোগ করুন!"

### মিথস্ক্রিয়ার উদাহরণ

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

## 3. Corrective RAG সিস্টেম

প্রথমে RAG Tool এবং Pre-emptive Context Load-এর পার্থক্য বোঝা দিয়ে শুরু করি

![RAG বনাম কনটেক্সট লোডিং](../../../translated_images/bn/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG একটি রিট্রিভাল সিস্টেমকে জেনারেটিভ মডেলের সঙ্গে একত্র করে। কোনো কোয়েরি করা হলে, রিট্রিভাল সিস্টেম একটি বাহ্যিক উৎস থেকে প্রাসঙ্গিক নথি বা তথ্য সংগ্রহ করে এবং এই সংগৃহীত তথ্য জেনারেটিভ মডেলের ইনপুটকে সমৃদ্ধ করতে ব্যবহৃত হয়। এর ফলে মডেল আরও নির্ভুল ও প্রাসঙ্গিক উত্তর তৈরি করতে পারে।

RAG সিস্টেমে, এজেন্ট একটি জ্ঞানভান্ডার থেকে প্রাসঙ্গিক তথ্য সংগ্রহ করে এবং উপযুক্ত উত্তর বা কাজ তৈরি করতে তা ব্যবহার করে।

### Corrective RAG পদ্ধতি

Corrective RAG পদ্ধতিতে AI এজেন্টের ত্রুটি সংশোধন ও নির্ভুলতা উন্নত করতে RAG কৌশল ব্যবহারের ওপর গুরুত্ব দেওয়া হয়। এর মধ্যে রয়েছে:

1. **প্রম্পটিং কৌশল**: প্রাসঙ্গিক তথ্য সংগ্রহে এজেন্টকে নির্দেশনা দেওয়ার জন্য নির্দিষ্ট প্রম্পট ব্যবহার।
2. **টুল**: এমন অ্যালগরিদম ও ব্যবস্থা প্রয়োগ, যা এজেন্টকে সংগৃহীত তথ্যের প্রাসঙ্গিকতা মূল্যায়ন এবং নির্ভুল উত্তর তৈরি করতে সক্ষম করে।
3. **মূল্যায়ন**: এজেন্টের কর্মদক্ষতা ধারাবাহিকভাবে মূল্যায়ন করা এবং নির্ভুলতা ও দক্ষতা বাড়াতে সমন্বয় করা।

#### উদাহরণ: সার্চ এজেন্টে Corrective RAG

ওয়েব থেকে তথ্য সংগ্রহ করে ব্যবহারকারীর প্রশ্নের উত্তর দেয়, এমন একটি সার্চ এজেন্ট বিবেচনা করুন। Corrective RAG পদ্ধতিতে থাকতে পারে:

1. **প্রম্পটিং কৌশল**: ব্যবহারকারীর ইনপুটের ভিত্তিতে সার্চ কোয়েরি তৈরি করা।
2. **টুল**: সার্চ ফলাফলকে ক্রমবিন্যাস ও ছাঁকাই করতে প্রাকৃতিক ভাষা প্রক্রিয়াকরণ এবং মেশিন লার্নিং অ্যালগরিদম ব্যবহার করা।
3. **মূল্যায়ন**: সংগৃহীত তথ্যের ভুল শনাক্ত ও সংশোধন করতে ব্যবহারকারীর মতামত বিশ্লেষণ করা।

### Travel Agent-এ Corrective RAG

Corrective RAG (Retrieval-Augmented Generation) ভুল সংশোধন করার পাশাপাশি তথ্য সংগ্রহ ও তৈরি করার AI-এর সক্ষমতা বাড়ায়। আরও নির্ভুল ও প্রাসঙ্গিক ভ্রমণ সুপারিশ দিতে Travel Agent কীভাবে Corrective RAG পদ্ধতি ব্যবহার করতে পারে, তা দেখা যাক।

এর মধ্যে রয়েছে:

- **প্রম্পটিং কৌশল:** প্রাসঙ্গিক তথ্য সংগ্রহে এজেন্টকে নির্দেশনা দেওয়ার জন্য নির্দিষ্ট প্রম্পট ব্যবহার।
- **টুল:** এমন অ্যালগরিদম ও ব্যবস্থা প্রয়োগ, যা এজেন্টকে সংগৃহীত তথ্যের প্রাসঙ্গিকতা মূল্যায়ন এবং নির্ভুল উত্তর তৈরি করতে সক্ষম করে।
- **মূল্যায়ন:** এজেন্টের কর্মদক্ষতা ধারাবাহিকভাবে মূল্যায়ন করা এবং নির্ভুলতা ও দক্ষতা বাড়াতে সমন্বয় করা।

#### Travel Agent-এ Corrective RAG প্রয়োগের ধাপ

1. **ব্যবহারকারীর সঙ্গে প্রাথমিক মিথস্ক্রিয়া**
   - Travel Agent ব্যবহারকারীর কাছ থেকে গন্তব্য, ভ্রমণের তারিখ, বাজেট এবং আগ্রহের মতো প্রাথমিক পছন্দগুলো সংগ্রহ করে।
   - উদাহরণ:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **তথ্য সংগ্রহ**
   - Travel Agent ব্যবহারকারীর পছন্দের ভিত্তিতে ফ্লাইট, থাকার ব্যবস্থা, দর্শনীয় স্থান এবং রেস্তোরাঁ সম্পর্কে তথ্য সংগ্রহ করে।
   - উদাহরণ:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **প্রাথমিক সুপারিশ তৈরি**
   - Travel Agent সংগৃহীত তথ্য ব্যবহার করে ব্যক্তিগত পছন্দ অনুযায়ী ভ্রমণসূচি তৈরি করে।
   - উদাহরণ:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **ব্যবহারকারীর মতামত সংগ্রহ**
   - Travel Agent প্রাথমিক সুপারিশগুলো সম্পর্কে ব্যবহারকারীর মতামত জানতে চায়।
   - উদাহরণ:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Corrective RAG প্রক্রিয়া**
   - **প্রম্পটিং কৌশল**: Travel Agent ব্যবহারকারীর মতামতের ভিত্তিতে নতুন সার্চ কোয়েরি তৈরি করে।
     - উদাহরণ:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **টুল**: Travel Agent নতুন সার্চ ফলাফলকে ক্রমবিন্যাস ও ছাঁকাই করতে অ্যালগরিদম ব্যবহার করে এবং ব্যবহারকারীর মতামতের ভিত্তিতে প্রাসঙ্গিকতার ওপর জোর দেয়।
     - উদাহরণ:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **মূল্যায়ন**: Travel Agent ব্যবহারকারীর মতামত বিশ্লেষণ করে এবং প্রয়োজনীয় সমন্বয় সাধন করে তার সুপারিশের প্রাসঙ্গিকতা ও নির্ভুলতা ধারাবাহিকভাবে মূল্যায়ন করে।
     - উদাহরণ:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### ব্যবহারিক উদাহরণ

Travel Agent-এ Corrective RAG পদ্ধতি যুক্ত করে লেখা একটি সরলীকৃত Python কোডের উদাহরণ নিচে দেওয়া হলো:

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

### আগাম প্রেক্ষাপট লোড

আগাম প্রেক্ষাপট লোডের মধ্যে কোনো প্রশ্ন প্রক্রিয়াকরণের আগে মডেলে প্রাসঙ্গিক প্রেক্ষাপট বা পটভূমির তথ্য লোড করা হয়। এর অর্থ হলো, শুরু থেকেই মডেলটির কাছে এই তথ্য থাকে, যা প্রক্রিয়া চলাকালে অতিরিক্ত ডেটা সংগ্রহের প্রয়োজন ছাড়াই আরও তথ্যসমৃদ্ধ উত্তর তৈরি করতে সাহায্য করতে পারে।

পাইথনে একটি ট্রাভেল এজেন্ট অ্যাপ্লিকেশনের ক্ষেত্রে আগাম প্রেক্ষাপট লোড দেখতে কেমন হতে পারে, তার একটি সহজ উদাহরণ এখানে দেওয়া হলো:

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

#### ব্যাখ্যা

1. **প্রারম্ভিকীকরণ (`__init__` মেথড)**: `TravelAgent` ক্লাসটি প্যারিস, টোকিও, নিউ ইয়র্ক ও সিডনির মতো জনপ্রিয় গন্তব্য সম্পর্কে তথ্যসহ একটি ডিকশনারি আগে থেকেই লোড করে। এই ডিকশনারিতে প্রতিটি গন্তব্যের দেশ, মুদ্রা, ভাষা এবং প্রধান আকর্ষণের মতো বিবরণ থাকে।

2. **তথ্য সংগ্রহ (`get_destination_info` মেথড)**: কোনো ব্যবহারকারী নির্দিষ্ট গন্তব্য সম্পর্কে জানতে চাইলে, `get_destination_info` মেথডটি আগে থেকে লোড করা প্রেক্ষাপট ডিকশনারি থেকে প্রাসঙ্গিক তথ্য সংগ্রহ করে।

প্রেক্ষাপট আগে থেকে লোড করে রাখলে, ট্রাভেল এজেন্ট অ্যাপ্লিকেশনটি বাস্তব সময়ে কোনো বাহ্যিক উৎস থেকে তথ্য সংগ্রহ না করেই ব্যবহারকারীর প্রশ্নের দ্রুত উত্তর দিতে পারে। এতে অ্যাপ্লিকেশনটি আরও দক্ষ ও সাড়াদানক্ষম হয়।

### পুনরাবৃত্তির আগে একটি লক্ষ্য দিয়ে পরিকল্পনার প্রাথমিক কাঠামো তৈরি

লক্ষ্য দিয়ে পরিকল্পনার প্রাথমিক কাঠামো তৈরির অর্থ হলো, একটি স্পষ্ট উদ্দেশ্য বা কাঙ্ক্ষিত ফলাফল মাথায় রেখে শুরু করা। শুরুতেই এই লক্ষ্য নির্ধারণ করে দিলে, মডেলটি পুনরাবৃত্তিমূলক প্রক্রিয়াজুড়ে একে পথনির্দেশক নীতি হিসেবে ব্যবহার করতে পারে। এটি নিশ্চিত করতে সাহায্য করে যে প্রতিটি পুনরাবৃত্তি কাঙ্ক্ষিত ফলাফল অর্জনের আরও কাছাকাছি নিয়ে যাচ্ছে, ফলে প্রক্রিয়াটি আরও দক্ষ ও লক্ষ্যভিত্তিক হয়।

পাইথনে একটি ট্রাভেল এজেন্টের জন্য পুনরাবৃত্তির আগে কীভাবে লক্ষ্য দিয়ে ভ্রমণ পরিকল্পনার প্রাথমিক কাঠামো তৈরি করা যায়, তার একটি উদাহরণ এখানে দেওয়া হলো:

### পরিস্থিতি

একজন ট্রাভেল এজেন্ট কোনো ক্লায়েন্টের জন্য কাস্টমাইজ করা ছুটির পরিকল্পনা করতে চান। লক্ষ্য হলো, ক্লায়েন্টের পছন্দ ও বাজেটের ভিত্তিতে তার সন্তুষ্টি সর্বাধিক করে এমন একটি ভ্রমণসূচি তৈরি করা।

### ধাপসমূহ

1. ক্লায়েন্টের পছন্দ ও বাজেট নির্ধারণ করুন।
2. এই পছন্দগুলোর ভিত্তিতে প্রাথমিক পরিকল্পনার কাঠামো তৈরি করুন।
3. ক্লায়েন্টের সন্তুষ্টি সর্বাধিক করার লক্ষ্যে পরিকল্পনাটি পরিমার্জন করতে পুনরাবৃত্তি করুন।

#### পাইথন কোড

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

#### কোডের ব্যাখ্যা

1. **প্রারম্ভিকীকরণ (`__init__` মেথড)**: `TravelAgent` ক্লাসটি সম্ভাব্য গন্তব্যের একটি তালিকা দিয়ে প্রারম্ভিকীকৃত হয়; প্রতিটি গন্তব্যের নাম, খরচ ও কার্যকলাপের ধরনের মতো বৈশিষ্ট্য থাকে।

2. **পরিকল্পনার প্রাথমিক কাঠামো তৈরি (`bootstrap_plan` মেথড)**: এই মেথডটি ক্লায়েন্টের পছন্দ ও বাজেটের ভিত্তিতে একটি প্রাথমিক ভ্রমণ পরিকল্পনা তৈরি করে। এটি গন্তব্যের তালিকার মধ্য দিয়ে একে একে যায় এবং কোনো গন্তব্য ক্লায়েন্টের পছন্দের সঙ্গে মিললে ও বাজেটের মধ্যে থাকলে সেটিকে পরিকল্পনায় যোগ করে।

3. **পছন্দের সঙ্গে মিল যাচাই (`match_preferences` মেথড)**: এই মেথডটি যাচাই করে কোনো গন্তব্য ক্লায়েন্টের পছন্দের সঙ্গে মেলে কি না।

4. **পরিকল্পনার পুনরাবৃত্তি (`iterate_plan` মেথড)**: এই মেথডটি ক্লায়েন্টের পছন্দ ও বাজেটের সীমাবদ্ধতা বিবেচনা করে পরিকল্পনার প্রতিটি গন্তব্যকে আরও উপযুক্ত কোনো গন্তব্য দিয়ে প্রতিস্থাপনের চেষ্টা করে প্রাথমিক পরিকল্পনাটি পরিমার্জন করে।

5. **খরচ গণনা (`calculate_cost` মেথড)**: এই মেথডটি সম্ভাব্য নতুন গন্তব্যসহ বর্তমান পরিকল্পনার মোট খরচ গণনা করে।

#### ব্যবহারের উদাহরণ

- **প্রাথমিক পরিকল্পনা**: ট্রাভেল এজেন্ট দর্শনীয় স্থান ঘোরার প্রতি ক্লায়েন্টের আগ্রহ এবং $2000 বাজেটের ভিত্তিতে একটি প্রাথমিক পরিকল্পনা তৈরি করেন।
- **পরিমার্জিত পরিকল্পনা**: ট্রাভেল এজেন্ট ক্লায়েন্টের পছন্দ ও বাজেট অনুযায়ী পরিকল্পনাটি পরিমার্জন করতে পুনরাবৃত্তি করেন।

একটি স্পষ্ট লক্ষ্য (যেমন, ক্লায়েন্টের সন্তুষ্টি সর্বাধিক করা) দিয়ে পরিকল্পনার প্রাথমিক কাঠামো তৈরি করে এবং পরিকল্পনাটি পরিমার্জন করতে পুনরাবৃত্তি করে, ট্রাভেল এজেন্ট ক্লায়েন্টের জন্য কাস্টমাইজ করা ও সর্বোত্তম ভ্রমণসূচি তৈরি করতে পারেন। এই পদ্ধতি নিশ্চিত করে যে ভ্রমণ পরিকল্পনাটি শুরু থেকেই ক্লায়েন্টের পছন্দ ও বাজেটের সঙ্গে সামঞ্জস্যপূর্ণ থাকে এবং প্রতিটি পুনরাবৃত্তির সঙ্গে উন্নত হয়।

### পুনঃক্রমায়ন ও স্কোর নির্ধারণে LLM-এর সুবিধা নেওয়া

পুনরুদ্ধার করা নথি বা তৈরি করা উত্তরের প্রাসঙ্গিকতা ও গুণমান মূল্যায়ন করে পুনঃক্রমায়ন ও স্কোর নির্ধারণে লার্জ ল্যাঙ্গুয়েজ মডেল (LLM) ব্যবহার করা যায়। এটি যেভাবে কাজ করে তা এখানে দেওয়া হলো:

**তথ্য পুনরুদ্ধার:** প্রাথমিক পুনরুদ্ধার ধাপে প্রশ্নের ভিত্তিতে সম্ভাব্য নথি বা উত্তরের একটি সেট সংগ্রহ করা হয়।

**পুনঃক্রমায়ন:** LLM এই সম্ভাব্য ফলাফলগুলো মূল্যায়ন করে এবং প্রাসঙ্গিকতা ও গুণমানের ভিত্তিতে সেগুলোর ক্রম পুনর্বিন্যাস করে। এই ধাপটি নিশ্চিত করে যে সবচেয়ে প্রাসঙ্গিক ও উচ্চমানের তথ্য আগে উপস্থাপন করা হয়।

**স্কোর নির্ধারণ:** LLM প্রতিটি সম্ভাব্য ফলাফলের প্রাসঙ্গিকতা ও গুণমান নির্দেশ করে স্কোর দেয়। এটি ব্যবহারকারীর জন্য সেরা উত্তর বা নথি বেছে নিতে সাহায্য করে।

পুনঃক্রমায়ন ও স্কোর নির্ধারণে LLM ব্যবহার করে সিস্টেমটি আরও নির্ভুল ও প্রেক্ষাপট-প্রাসঙ্গিক তথ্য দিতে পারে, যা সামগ্রিক ব্যবহারকারীর অভিজ্ঞতা উন্নত করে।

পাইথনে ব্যবহারকারীর পছন্দের ভিত্তিতে ভ্রমণ গন্তব্যগুলোর পুনঃক্রমায়ন ও স্কোর নির্ধারণে কোনো ট্রাভেল এজেন্ট কীভাবে লার্জ ল্যাঙ্গুয়েজ মডেল (LLM) ব্যবহার করতে পারে, তার একটি উদাহরণ এখানে দেওয়া হলো:

#### পরিস্থিতি - পছন্দের ভিত্তিতে ভ্রমণ

একজন ট্রাভেল এজেন্ট ক্লায়েন্টের পছন্দের ভিত্তিতে সেরা ভ্রমণ গন্তব্যগুলো সুপারিশ করতে চান। সবচেয়ে প্রাসঙ্গিক বিকল্পগুলো উপস্থাপন করা নিশ্চিত করতে LLM গন্তব্যগুলোর পুনঃক্রমায়ন ও স্কোর নির্ধারণে সাহায্য করবে।

#### ধাপসমূহ:

1. ব্যবহারকারীর পছন্দ সংগ্রহ করুন।
2. সম্ভাব্য ভ্রমণ গন্তব্যের একটি তালিকা সংগ্রহ করুন।
3. ব্যবহারকারীর পছন্দের ভিত্তিতে গন্তব্যগুলোর পুনঃক্রমায়ন ও স্কোর নির্ধারণে LLM ব্যবহার করুন।

Azure OpenAI Services ব্যবহার করতে আগের উদাহরণটি কীভাবে হালনাগাদ করা যায়, তা এখানে দেখানো হলো:

#### প্রয়োজনীয়তা

1. আপনার একটি Azure সাবস্ক্রিপশন থাকতে হবে।
2. একটি Azure OpenAI রিসোর্স তৈরি করুন এবং আপনার API key সংগ্রহ করুন।

#### পাইথন কোডের উদাহরণ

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

#### কোডের ব্যাখ্যা - Preference Booker

1. **প্রারম্ভিকীকরণ**: `TravelAgent` ক্লাসটি সম্ভাব্য ভ্রমণ গন্তব্যের একটি তালিকা দিয়ে প্রারম্ভিকীকৃত হয়; প্রতিটি গন্তব্যের নাম ও বর্ণনার মতো বৈশিষ্ট্য থাকে।

2. **সুপারিশ সংগ্রহ (`get_recommendations` মেথড)**: এই মেথডটি ব্যবহারকারীর পছন্দের ভিত্তিতে Azure OpenAI সার্ভিসের জন্য একটি প্রম্পট তৈরি করে এবং পুনঃক্রমায়িত ও স্কোর নির্ধারিত গন্তব্য পেতে Azure OpenAI API-তে HTTP POST অনুরোধ পাঠায়।

3. **প্রম্পট তৈরি (`generate_prompt` মেথড)**: এই মেথডটি Azure OpenAI-এর জন্য একটি প্রম্পট তৈরি করে, যাতে ব্যবহারকারীর পছন্দ ও গন্তব্যের তালিকা অন্তর্ভুক্ত থাকে। প্রম্পটটি দেওয়া পছন্দের ভিত্তিতে গন্তব্যগুলোর পুনঃক্রমায়ন ও স্কোর নির্ধারণ করতে মডেলকে নির্দেশনা দেয়।

4. **API কল**: Azure OpenAI API এন্ডপয়েন্টে HTTP POST অনুরোধ পাঠাতে `requests` লাইব্রেরি ব্যবহার করা হয়। প্রতিক্রিয়ায় পুনঃক্রমায়িত ও স্কোর নির্ধারিত গন্তব্যগুলো থাকে।

5. **ব্যবহারের উদাহরণ**: ট্রাভেল এজেন্ট ব্যবহারকারীর পছন্দ (যেমন, দর্শনীয় স্থান ঘোরা ও বৈচিত্র্যময় সংস্কৃতির প্রতি আগ্রহ) সংগ্রহ করেন এবং ভ্রমণ গন্তব্যের পুনঃক্রমায়িত ও স্কোর নির্ধারিত সুপারিশ পেতে Azure OpenAI সার্ভিস ব্যবহার করেন।

`your_azure_openai_api_key`-এর জায়গায় আপনার প্রকৃত Azure OpenAI API key এবং `https://your-endpoint.com/...`-এর জায়গায় আপনার Azure OpenAI ডিপ্লয়মেন্টের প্রকৃত এন্ডপয়েন্ট URL বসাতে ভুলবেন না।

পুনঃক্রমায়ন ও স্কোর নির্ধারণে LLM ব্যবহার করে ট্রাভেল এজেন্ট ক্লায়েন্টদের আরও ব্যক্তিগতকৃত ও প্রাসঙ্গিক ভ্রমণ সুপারিশ দিতে পারেন, যা তাদের সামগ্রিক অভিজ্ঞতা উন্নত করে।

### RAG: প্রম্পটিং কৌশল নাকি টুল

AI এজেন্ট তৈরির ক্ষেত্রে Retrieval-Augmented Generation (RAG) একই সঙ্গে প্রম্পটিং কৌশল ও টুল—দুইভাবেই ব্যবহার করা যেতে পারে। এ দুটির পার্থক্য বুঝলে আপনার প্রকল্পে RAG আরও কার্যকরভাবে কাজে লাগাতে পারবেন।

#### প্রম্পটিং কৌশল হিসেবে RAG

**এটি কী?**

- প্রম্পটিং কৌশল হিসেবে RAG-এর মধ্যে একটি বৃহৎ করপাস বা ডেটাবেস থেকে প্রাসঙ্গিক তথ্য পুনরুদ্ধারে নির্দেশনা দেওয়ার জন্য নির্দিষ্ট প্রশ্ন বা প্রম্পট তৈরি করা হয়। এরপর এই তথ্য ব্যবহার করে উত্তর বা পদক্ষেপ তৈরি করা হয়।

**এটি যেভাবে কাজ করে:**

1. **প্রম্পট তৈরি**: নির্দিষ্ট কাজ বা ব্যবহারকারীর ইনপুটের ভিত্তিতে সুগঠিত প্রম্পট বা প্রশ্ন তৈরি করুন।
2. **তথ্য পুনরুদ্ধার**: আগে থেকে থাকা জ্ঞানভান্ডার বা ডেটাসেট থেকে প্রাসঙ্গিক তথ্য খুঁজতে প্রম্পট ব্যবহার করুন।
3. **উত্তর তৈরি**: পুনরুদ্ধার করা তথ্যের সঙ্গে জেনারেটিভ AI মডেল মিলিয়ে একটি ব্যাপক ও সুসংগত উত্তর তৈরি করুন।

**ট্রাভেল এজেন্টের উদাহরণ**:

- ব্যবহারকারীর ইনপুট: "আমি প্যারিসের জাদুঘরগুলো ঘুরে দেখতে চাই।"
- প্রম্পট: "প্যারিসের সেরা জাদুঘরগুলো খুঁজুন।"
- পুনরুদ্ধার করা তথ্য: লুভর মিউজিয়াম, মুসে দ’অরসে ইত্যাদি সম্পর্কে বিবরণ।
- তৈরি করা উত্তর: "প্যারিসের কয়েকটি সেরা জাদুঘর হলো: লুভর মিউজিয়াম, মুসে দ’অরসে এবং সেন্টার পম্পিদু।"

#### টুল হিসেবে RAG

**এটি কী?**

- টুল হিসেবে RAG হলো একটি সমন্বিত সিস্টেম, যা তথ্য পুনরুদ্ধার ও তৈরি করার প্রক্রিয়া স্বয়ংক্রিয় করে। ফলে ডেভেলপাররা প্রতিটি প্রশ্নের জন্য হাতে করে প্রম্পট তৈরি না করেই জটিল AI কার্যকারিতা সহজে বাস্তবায়ন করতে পারেন।

**এটি যেভাবে কাজ করে:**

1. **সমন্বয়**: AI এজেন্টের আর্কিটেকচারের মধ্যে RAG যুক্ত করুন, যাতে এটি স্বয়ংক্রিয়ভাবে তথ্য পুনরুদ্ধার ও তৈরির কাজ সামলাতে পারে।
2. **স্বয়ংক্রিয়করণ**: প্রতিটি ধাপের জন্য সুস্পষ্ট প্রম্পটের প্রয়োজন ছাড়াই, ব্যবহারকারীর ইনপুট গ্রহণ থেকে চূড়ান্ত উত্তর তৈরি পর্যন্ত পুরো প্রক্রিয়াটি টুলটি পরিচালনা করে।
3. **দক্ষতা**: তথ্য পুনরুদ্ধার ও তৈরির প্রক্রিয়া সহজ করে এজেন্টের কার্যকারিতা বাড়ায়, ফলে আরও দ্রুত ও নির্ভুল উত্তর দেওয়া সম্ভব হয়।

**ট্রাভেল এজেন্টের উদাহরণ**:

- ব্যবহারকারীর ইনপুট: "আমি প্যারিসের জাদুঘরগুলো ঘুরে দেখতে চাই।"
- RAG টুল: স্বয়ংক্রিয়ভাবে জাদুঘর সম্পর্কে তথ্য সংগ্রহ করে এবং একটি উত্তর তৈরি করে।
- তৈরি করা উত্তর: "প্যারিসের কয়েকটি সেরা জাদুঘর হলো: লুভর মিউজিয়াম, মুসে দ’অরসে এবং সেন্টার পম্পিদু।"

### তুলনা

| দিক                  | প্রম্পটিং কৌশল                                             | টুল                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ম্যানুয়াল বনাম স্বয়ংক্রিয়**| প্রতিটি প্রশ্নের জন্য ম্যানুয়ালি প্রম্পট তৈরি।               | তথ্য পুনরুদ্ধার ও তৈরির স্বয়ংক্রিয় প্রক্রিয়া।       |
| **নিয়ন্ত্রণ**            | তথ্য পুনরুদ্ধার প্রক্রিয়ার ওপর বেশি নিয়ন্ত্রণ দেয়।             | তথ্য পুনরুদ্ধার ও তৈরির কাজ সহজ ও স্বয়ংক্রিয় করে।|
| **নমনীয়তা**        | নির্দিষ্ট প্রয়োজন অনুসারে কাস্টম প্রম্পট তৈরি করা যায়।      | বৃহৎ পরিসরে বাস্তবায়নের জন্য আরও দক্ষ।       |
| **জটিলতা**         | প্রম্পট তৈরি ও পরিমার্জন করতে হয়।                  | AI এজেন্টের আর্কিটেকচারের মধ্যে সহজে সমন্বিত করা যায়। |

### ব্যবহারিক উদাহরণ

**প্রম্পটিং কৌশলের উদাহরণ:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**টুলের উদাহরণ:**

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

### প্রাসঙ্গিকতা মূল্যায়ন

AI এজেন্টের কার্যকারিতার একটি গুরুত্বপূর্ণ দিক হলো প্রাসঙ্গিকতা মূল্যায়ন। এটি নিশ্চিত করে যে এজেন্টের পুনরুদ্ধার করা ও তৈরি করা তথ্য ব্যবহারকারীর জন্য উপযুক্ত, নির্ভুল ও উপযোগী। চলুন, ব্যবহারিক উদাহরণ ও কৌশলসহ AI এজেন্টে প্রাসঙ্গিকতা কীভাবে মূল্যায়ন করা যায় তা দেখে নেওয়া যাক।

#### প্রাসঙ্গিকতা মূল্যায়নের মূল ধারণা

1. **প্রেক্ষাপট সচেতনতা**:
   - প্রাসঙ্গিক তথ্য পুনরুদ্ধার ও তৈরি করতে এজেন্টকে ব্যবহারকারীর প্রশ্নের প্রেক্ষাপট বুঝতে হবে।
   - উদাহরণ: কোনো ব্যবহারকারী "প্যারিসের সেরা রেস্তোরাঁ" জানতে চাইলে, এজেন্টের উচিত খাবারের ধরন ও বাজেটের মতো ব্যবহারকারীর পছন্দ বিবেচনা করা।

2. **নির্ভুলতা**:
   - এজেন্টের দেওয়া তথ্য সত্যনিষ্ঠ, সঠিক ও হালনাগাদ হওয়া উচিত।
   - উদাহরণ: পুরোনো বা বন্ধ রেস্তোরাঁর পরিবর্তে বর্তমানে খোলা এবং ভালো পর্যালোচনা পাওয়া রেস্তোরাঁ সুপারিশ করা।

3. **ব্যবহারকারীর অভিপ্রায়**:
   - সবচেয়ে প্রাসঙ্গিক তথ্য দিতে এজেন্টের উচিত প্রশ্নের পেছনে ব্যবহারকারীর অভিপ্রায় অনুমান করা।
   - উদাহরণ: কোনো ব্যবহারকারী "সাশ্রয়ী হোটেল" চাইলে, এজেন্টের উচিত কম খরচের বিকল্পগুলোকে অগ্রাধিকার দেওয়া।

4. **প্রতিক্রিয়া চক্র**:
   - ব্যবহারকারীর প্রতিক্রিয়া নিয়মিত সংগ্রহ ও বিশ্লেষণ এজেন্টকে প্রাসঙ্গিকতা মূল্যায়নের প্রক্রিয়া পরিমার্জন করতে সাহায্য করে।
   - উদাহরণ: ভবিষ্যতের উত্তর উন্নত করতে আগের সুপারিশ সম্পর্কে ব্যবহারকারীর রেটিং ও মতামত অন্তর্ভুক্ত করা।

#### প্রাসঙ্গিকতা মূল্যায়নের ব্যবহারিক কৌশল

1. **প্রাসঙ্গিকতার স্কোর নির্ধারণ**:
   - প্রতিটি পুনরুদ্ধার করা আইটেম ব্যবহারকারীর প্রশ্ন ও পছন্দের সঙ্গে কতটা মেলে তার ভিত্তিতে প্রাসঙ্গিকতার স্কোর দিন।
   - উদাহরণ:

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

2. **ফিল্টার ও র‍্যাঙ্কিং**:
   - অপ্রাসঙ্গিক আইটেমগুলো বাদ দিন এবং বাকি আইটেমগুলোকে প্রাসঙ্গিকতার স্কোরের ভিত্তিতে সাজান।
   - উদাহরণ:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **ন্যাচারাল ল্যাঙ্গুয়েজ প্রসেসিং (NLP)**:
   - ব্যবহারকারীর প্রশ্ন বুঝতে এবং প্রাসঙ্গিক তথ্য পুনরুদ্ধার করতে NLP কৌশল ব্যবহার করুন।
   - উদাহরণ:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **ব্যবহারকারীর প্রতিক্রিয়া সমন্বয়**:
   - দেওয়া সুপারিশ সম্পর্কে ব্যবহারকারীর প্রতিক্রিয়া সংগ্রহ করুন এবং ভবিষ্যতের প্রাসঙ্গিকতা মূল্যায়ন সমন্বয় করতে তা ব্যবহার করুন।
   - উদাহরণ:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### উদাহরণ: ট্রাভেল এজেন্টে প্রাসঙ্গিকতা মূল্যায়ন

ভ্রমণ সুপারিশের প্রাসঙ্গিকতা কীভাবে মূল্যায়ন করা যায়, তার একটি ব্যবহারিক উদাহরণ এখানে দেওয়া হলো:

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

### অভিপ্রায় বুঝে অনুসন্ধান

অভিপ্রায় বুঝে অনুসন্ধানের মধ্যে রয়েছে ব্যবহারকারীর প্রশ্নের পেছনের উদ্দেশ্য বা লক্ষ্য বোঝা ও ব্যাখ্যা করা, যাতে সবচেয়ে প্রাসঙ্গিক ও উপযোগী তথ্য পুনরুদ্ধার ও তৈরি করা যায়। এই পদ্ধতি শুধু কীওয়ার্ড মেলানোর চেয়ে এগিয়ে যায় এবং ব্যবহারকারীর প্রকৃত প্রয়োজন ও প্রেক্ষাপট বোঝার ওপর জোর দেয়।

#### অভিপ্রায় বুঝে অনুসন্ধানের মূল ধারণা

1. **ব্যবহারকারীর অভিপ্রায় বোঝা**:
   - ব্যবহারকারীর অভিপ্রায়কে তিনটি প্রধান ধরনে ভাগ করা যায়: তথ্যভিত্তিক, নেভিগেশনাল এবং লেনদেনমূলক।
     - **তথ্যভিত্তিক অভিপ্রায়**: ব্যবহারকারী কোনো বিষয় সম্পর্কে তথ্য খোঁজেন (যেমন, "প্যারিসের সেরা জাদুঘরগুলো কী কী?")।
     - **নেভিগেশনাল অভিপ্রায়**: ব্যবহারকারী কোনো নির্দিষ্ট ওয়েবসাইট বা পৃষ্ঠায় যেতে চান (যেমন, "লুভর মিউজিয়ামের অফিসিয়াল ওয়েবসাইট")।
     - **লেনদেনমূলক অভিপ্রায়**: ব্যবহারকারী কোনো লেনদেন করতে চান, যেমন ফ্লাইট বুক করা বা কিছু কেনা (যেমন, "প্যারিসের ফ্লাইট বুক করুন")।

2. **প্রেক্ষাপট সচেতনতা**:
   - ব্যবহারকারীর প্রশ্নের প্রেক্ষাপট বিশ্লেষণ করলে তার অভিপ্রায় সঠিকভাবে শনাক্ত করা সহজ হয়। এর মধ্যে আগের কথোপকথন, ব্যবহারকারীর পছন্দ এবং বর্তমান প্রশ্নের নির্দিষ্ট বিবরণ বিবেচনা করা অন্তর্ভুক্ত।

3. **ন্যাচারাল ল্যাঙ্গুয়েজ প্রসেসিং (NLP)**:
   - ব্যবহারকারীদের দেওয়া স্বাভাবিক ভাষার প্রশ্ন বুঝতে ও ব্যাখ্যা করতে NLP কৌশল ব্যবহার করা হয়। এর মধ্যে সত্তা শনাক্তকরণ, অনুভূতি বিশ্লেষণ এবং প্রশ্ন পার্স করার মতো কাজ অন্তর্ভুক্ত।

4. **ব্যক্তিগতকরণ**:
   - ব্যবহারকারীর ইতিহাস, পছন্দ ও প্রতিক্রিয়ার ভিত্তিতে অনুসন্ধানের ফল ব্যক্তিগতকরণ করলে পুনরুদ্ধার করা তথ্যের প্রাসঙ্গিকতা বাড়ে।

#### ব্যবহারিক উদাহরণ: ট্রাভেল এজেন্টে অভিপ্রায় বুঝে অনুসন্ধান

অভিপ্রায় বুঝে অনুসন্ধান কীভাবে বাস্তবায়ন করা যায় তা দেখতে ট্রাভেল এজেন্টকে উদাহরণ হিসেবে নেওয়া যাক।

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **ব্যবহারকারীর অভিপ্রায় বোঝা**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **প্রসঙ্গ সম্পর্কে সচেতনতা**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **ফলাফল অনুসন্ধান ও ব্যক্তিগতকরণ**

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

5. **ব্যবহারের উদাহরণ**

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

## 4. একটি টুল হিসেবে কোড তৈরি

কোড তৈরির এজেন্টরা জটিল সমস্যার সমাধান এবং কাজ স্বয়ংক্রিয় করতে কোড লেখার ও চালানোর জন্য AI মডেল ব্যবহার করে।

### কোড তৈরির এজেন্ট

কোড তৈরির এজেন্টরা কোড লেখার ও চালানোর জন্য জেনারেটিভ AI মডেল ব্যবহার করে। এসব এজেন্ট জটিল সমস্যা সমাধান করতে, কাজ স্বয়ংক্রিয় করতে এবং বিভিন্ন প্রোগ্রামিং ভাষায় কোড তৈরি ও চালানোর মাধ্যমে মূল্যবান অন্তর্দৃষ্টি দিতে পারে।

#### ব্যবহারিক প্রয়োগ

1. **স্বয়ংক্রিয় কোড তৈরি**: ডেটা বিশ্লেষণ, ওয়েব স্ক্র্যাপিং বা মেশিন লার্নিংয়ের মতো নির্দিষ্ট কাজের জন্য কোড স্নিপেট তৈরি করুন।
2. **RAG হিসেবে SQL**: ডেটাবেস থেকে ডেটা পুনরুদ্ধার ও পরিচালনা করতে SQL কোয়েরি ব্যবহার করুন।
3. **সমস্যা সমাধান**: অ্যালগরিদম অপ্টিমাইজ করা বা ডেটা বিশ্লেষণের মতো নির্দিষ্ট সমস্যা সমাধান করতে কোড তৈরি ও চালান।

#### উদাহরণ: ডেটা বিশ্লেষণের জন্য কোড তৈরির এজেন্ট

কল্পনা করুন, আপনি একটি কোড তৈরির এজেন্ট ডিজাইন করছেন। এটি যেভাবে কাজ করতে পারে তা হলো:

1. **কাজ**: প্রবণতা ও ধরন শনাক্ত করতে একটি ডেটাসেট বিশ্লেষণ করুন।
2. **ধাপসমূহ**:
   - ডেটাসেটটি ডেটা বিশ্লেষণের টুলে লোড করুন।
   - ডেটা ফিল্টার ও একত্রিত করতে SQL কোয়েরি তৈরি করুন।
   - কোয়েরিগুলো চালান এবং ফলাফল পুনরুদ্ধার করুন।
   - ভিজ্যুয়ালাইজেশন ও অন্তর্দৃষ্টি তৈরি করতে ফলাফলগুলো ব্যবহার করুন।
3. **প্রয়োজনীয় সংস্থান**: ডেটাসেট, ডেটা বিশ্লেষণের টুল এবং SQL সক্ষমতায় অ্যাক্সেস।
4. **অভিজ্ঞতা**: ভবিষ্যতের বিশ্লেষণের নির্ভুলতা ও প্রাসঙ্গিকতা উন্নত করতে পূর্ববর্তী বিশ্লেষণের ফলাফল ব্যবহার করুন।

### উদাহরণ: ট্রাভেল এজেন্টের জন্য কোড তৈরির এজেন্ট

এই উদাহরণে, জেনারেটিভ AI ব্যবহার করে কোড তৈরি ও চালানোর মাধ্যমে ব্যবহারকারীদের ভ্রমণ পরিকল্পনায় সহায়তা করার জন্য আমরা ট্রাভেল এজেন্ট নামে একটি কোড তৈরির এজেন্ট ডিজাইন করব। এই এজেন্ট ভ্রমণের বিকল্প খুঁজে বের করা, ফলাফল ফিল্টার করা এবং ভ্রমণসূচি সংকলনের মতো কাজ সামলাতে পারে।

#### কোড তৈরির এজেন্টের সংক্ষিপ্ত বিবরণ

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**: গন্তব্য, ভ্রমণের তারিখ, বাজেট এবং আগ্রহের মতো ব্যবহারকারীর দেওয়া তথ্য সংগ্রহ করে।
2. **ডেটা আনার জন্য কোড তৈরি**: ফ্লাইট, হোটেল এবং দর্শনীয় স্থান সম্পর্কে ডেটা পুনরুদ্ধারের জন্য কোড স্নিপেট তৈরি করে।
3. **তৈরি করা কোড চালানো**: তাৎক্ষণিক তথ্য আনতে তৈরি করা কোড চালায়।
4. **ভ্রমণসূচি তৈরি**: সংগৃহীত ডেটা একটি ব্যক্তিগতকৃত ভ্রমণ পরিকল্পনায় সংকলন করে।
5. **প্রতিক্রিয়ার ভিত্তিতে সমন্বয়**: ব্যবহারকারীর প্রতিক্রিয়া গ্রহণ করে এবং ফলাফল পরিমার্জনের প্রয়োজন হলে কোড পুনরায় তৈরি করে।

#### ধাপে ধাপে বাস্তবায়ন

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **ডেটা আনার জন্য কোড তৈরি**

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

3. **তৈরি করা কোড চালানো**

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

4. **ভ্রমণসূচি তৈরি**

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

5. **প্রতিক্রিয়ার ভিত্তিতে সমন্বয়**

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

### পরিবেশ সম্পর্কে সচেতনতা ও যুক্তি কাজে লাগানো

টেবিলের স্কিমার ভিত্তিতে কাজ করলে পরিবেশ সম্পর্কে সচেতনতা ও যুক্তি কাজে লাগিয়ে কোয়েরি তৈরির প্রক্রিয়া সত্যিই উন্নত করা যায়।

এটি কীভাবে করা যায় তার একটি উদাহরণ এখানে দেওয়া হলো:

1. **স্কিমা বোঝা**: সিস্টেমটি টেবিলের স্কিমা বুঝবে এবং কোয়েরি তৈরির ভিত্তি হিসেবে এই তথ্য ব্যবহার করবে।
2. **প্রতিক্রিয়ার ভিত্তিতে সমন্বয়**: সিস্টেমটি প্রতিক্রিয়ার ভিত্তিতে ব্যবহারকারীর পছন্দ সমন্বয় করবে এবং স্কিমার কোন ক্ষেত্রগুলো আপডেট করা দরকার তা যুক্তি দিয়ে নির্ধারণ করবে।
3. **কোয়েরি তৈরি ও চালানো**: নতুন পছন্দের ভিত্তিতে হালনাগাদ ফ্লাইট ও হোটেলের ডেটা আনতে সিস্টেমটি কোয়েরি তৈরি ও চালাবে।

এই ধারণাগুলো অন্তর্ভুক্ত করা একটি হালনাগাদ Python কোডের উদাহরণ নিচে দেওয়া হলো:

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

#### ব্যাখ্যা - প্রতিক্রিয়ার ভিত্তিতে বুকিং

1. **স্কিমা সম্পর্কে সচেতনতা**: `schema` ডিকশনারি নির্ধারণ করে প্রতিক্রিয়ার ভিত্তিতে কীভাবে পছন্দ সমন্বয় করা উচিত। এতে `favorites` এবং `avoid`-এর মতো ক্ষেত্র ও সংশ্লিষ্ট সমন্বয় অন্তর্ভুক্ত রয়েছে।
2. **পছন্দ সমন্বয় (`adjust_based_on_feedback` মেথড)**: এই মেথডটি ব্যবহারকারীর প্রতিক্রিয়া ও স্কিমার ভিত্তিতে পছন্দ সমন্বয় করে।
3. **পরিবেশভিত্তিক সমন্বয় (`adjust_based_on_environment` মেথড)**: এই মেথডটি স্কিমা ও প্রতিক্রিয়ার ভিত্তিতে সমন্বয়গুলো কাস্টমাইজ করে।
4. **কোয়েরি তৈরি ও চালানো**: সমন্বয় করা পছন্দের ভিত্তিতে হালনাগাদ ফ্লাইট ও হোটেলের ডেটা আনার জন্য সিস্টেমটি কোড তৈরি করে এবং এই কোয়েরিগুলো চালানোর প্রক্রিয়া সিমুলেট করে।
5. **ভ্রমণসূচি তৈরি**: নতুন ফ্লাইট, হোটেল ও দর্শনীয় স্থানের ডেটার ভিত্তিতে সিস্টেমটি একটি হালনাগাদ ভ্রমণসূচি তৈরি করে।

সিস্টেমটিকে পরিবেশ সম্পর্কে সচেতন করে এবং স্কিমার ভিত্তিতে যুক্তি প্রয়োগ করলে এটি আরও নির্ভুল ও প্রাসঙ্গিক কোয়েরি তৈরি করতে পারে, যা আরও ভালো ভ্রমণ সুপারিশ এবং আরও ব্যক্তিগতকৃত ব্যবহারকারী অভিজ্ঞতার দিকে নিয়ে যায়।

### Retrieval-Augmented Generation (RAG) কৌশল হিসেবে SQL ব্যবহার

SQL (Structured Query Language) ডেটাবেসের সঙ্গে কাজ করার একটি শক্তিশালী টুল। Retrieval-Augmented Generation (RAG) পদ্ধতির অংশ হিসেবে ব্যবহার করলে, SQL ডেটাবেস থেকে প্রাসঙ্গিক ডেটা পুনরুদ্ধার করে AI এজেন্টে উত্তর বা কার্যক্রম জানাতে ও তৈরি করতে পারে। ট্রাভেল এজেন্টের প্রেক্ষাপটে RAG কৌশল হিসেবে SQL কীভাবে ব্যবহার করা যায়, তা দেখে নেওয়া যাক।

#### মূল ধারণা

1. **ডেটাবেসের সঙ্গে মিথস্ক্রিয়া**:
   - ডেটাবেসে কোয়েরি চালানো, প্রাসঙ্গিক তথ্য পুনরুদ্ধার করা এবং ডেটা পরিচালনা করতে SQL ব্যবহার করা হয়।
   - উদাহরণ: ভ্রমণ ডেটাবেস থেকে ফ্লাইটের বিবরণ, হোটেলের তথ্য এবং দর্শনীয় স্থানের তথ্য আনা।

2. **RAG-এর সঙ্গে একীভূতকরণ**:
   - ব্যবহারকারীর ইনপুট ও পছন্দের ভিত্তিতে SQL কোয়েরি তৈরি করা হয়।
   - এরপর সংগৃহীত ডেটা ব্যক্তিগতকৃত সুপারিশ বা কার্যক্রম তৈরিতে ব্যবহার করা হয়।

3. **গতিশীল কোয়েরি তৈরি**:
   - AI এজেন্ট প্রসঙ্গ ও ব্যবহারকারীর প্রয়োজনের ভিত্তিতে গতিশীল SQL কোয়েরি তৈরি করে।
   - উদাহরণ: বাজেট, তারিখ এবং আগ্রহের ভিত্তিতে ফলাফল ফিল্টার করতে SQL কোয়েরি কাস্টমাইজ করা।

#### প্রয়োগ

- **স্বয়ংক্রিয় কোড তৈরি**: নির্দিষ্ট কাজের জন্য কোড স্নিপেট তৈরি করুন।
- **RAG হিসেবে SQL**: ডেটা পরিচালনা করতে SQL কোয়েরি ব্যবহার করুন।
- **সমস্যা সমাধান**: সমস্যা সমাধানের জন্য কোড তৈরি ও চালান।

**উদাহরণ**:
ডেটা বিশ্লেষণের একটি এজেন্ট:

1. **কাজ**: প্রবণতা খুঁজে বের করতে একটি ডেটাসেট বিশ্লেষণ করুন।
2. **ধাপসমূহ**:
   - ডেটাসেটটি লোড করুন।
   - ডেটা ফিল্টার করতে SQL কোয়েরি তৈরি করুন।
   - কোয়েরি চালান এবং ফলাফল পুনরুদ্ধার করুন।
   - ভিজ্যুয়ালাইজেশন ও অন্তর্দৃষ্টি তৈরি করুন।
3. **সংস্থান**: ডেটাসেটে অ্যাক্সেস, SQL সক্ষমতা।
4. **অভিজ্ঞতা**: ভবিষ্যতের বিশ্লেষণ উন্নত করতে পূর্ববর্তী ফলাফল ব্যবহার করুন।

#### ব্যবহারিক উদাহরণ: ট্রাভেল এজেন্টে SQL ব্যবহার

1. **ব্যবহারকারীর পছন্দ সংগ্রহ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL কোয়েরি তৈরি**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL কোয়েরি চালানো**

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

4. **সুপারিশ তৈরি**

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

#### SQL কোয়েরির উদাহরণ

1. **ফ্লাইট কোয়েরি**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **হোটেল কোয়েরি**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **দর্শনীয় স্থান সম্পর্কিত কোয়েরি**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Retrieval-Augmented Generation (RAG) কৌশলের অংশ হিসেবে SQL ব্যবহার করে, ট্রাভেল এজেন্টের মতো AI এজেন্টরা নির্ভুল ও ব্যক্তিগতকৃত সুপারিশ দিতে প্রাসঙ্গিক ডেটা গতিশীলভাবে পুনরুদ্ধার ও ব্যবহার করতে পারে।

### মেটাকগনিশনের উদাহরণ

মেটাকগনিশনের একটি বাস্তবায়ন দেখানোর জন্য, আসুন এমন একটি সরল এজেন্ট তৈরি করি, যা কোনো সমস্যা সমাধানের সময় *নিজের সিদ্ধান্ত গ্রহণের প্রক্রিয়া নিয়ে চিন্তা করে*। এই উদাহরণে, আমরা এমন একটি সিস্টেম তৈরি করব যেখানে একটি এজেন্ট হোটেল বেছে নেওয়ার প্রক্রিয়া অপ্টিমাইজ করার চেষ্টা করে, কিন্তু পরে নিজের যুক্তি মূল্যায়ন করে এবং ভুল বা অনুকূল নয় এমন নির্বাচন করলে তার কৌশল সমন্বয় করে।

আমরা একটি সাধারণ উদাহরণ ব্যবহার করে এটি সিমুলেট করব, যেখানে এজেন্ট মূল্য ও গুণমানের সমন্বয়ের ভিত্তিতে হোটেল নির্বাচন করে, কিন্তু নিজের সিদ্ধান্ত নিয়ে "চিন্তা" করে এবং সেই অনুযায়ী সমন্বয় করে।

#### এটি কীভাবে মেটাকগনিশন বোঝায়:

1. **প্রাথমিক সিদ্ধান্ত**: গুণমানের প্রভাব না বুঝেই এজেন্ট সবচেয়ে সস্তা হোটেলটি বেছে নেবে।
2. **চিন্তা ও মূল্যায়ন**: প্রাথমিক নির্বাচনের পর, ব্যবহারকারীর প্রতিক্রিয়া ব্যবহার করে এজেন্ট যাচাই করবে হোটেলটি "খারাপ" পছন্দ কি না। হোটেলটির গুণমান খুব কম ছিল বলে জানতে পারলে, এটি নিজের যুক্তি নিয়ে চিন্তা করবে।
3. **কৌশল সমন্বয়**: নিজের চিন্তার ভিত্তিতে এজেন্ট তার কৌশল সমন্বয় করে "সবচেয়ে সস্তা" থেকে "সর্বোচ্চ_গুণমান"-এ বদলে ফেলে, ফলে পরবর্তী পুনরাবৃত্তিগুলোতে তার সিদ্ধান্ত গ্রহণের প্রক্রিয়া উন্নত হয়।

এখানে একটি উদাহরণ দেওয়া হলো:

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

#### এজেন্টের মেটাকগনিশন সক্ষমতা

এখানে মূল বিষয় হলো এজেন্টের এই সক্ষমতা:
- নিজের আগের পছন্দ ও সিদ্ধান্ত গ্রহণের প্রক্রিয়া মূল্যায়ন করা।
- সেই চিন্তার ভিত্তিতে নিজের কৌশল সমন্বয় করা, অর্থাৎ কার্যক্ষেত্রে মেটাকগনিশন প্রয়োগ করা।

এটি মেটাকগনিশনের একটি সরল রূপ, যেখানে সিস্টেম অভ্যন্তরীণ প্রতিক্রিয়ার ভিত্তিতে নিজের যুক্তি প্রয়োগের প্রক্রিয়া সমন্বয় করতে সক্ষম।

### উপসংহার

মেটাকগনিশন একটি শক্তিশালী টুল, যা AI এজেন্টের সক্ষমতা উল্লেখযোগ্যভাবে বাড়াতে পারে। মেটাকগনিটিভ প্রক্রিয়া অন্তর্ভুক্ত করে আপনি আরও বুদ্ধিমান, অভিযোজনক্ষম ও দক্ষ এজেন্ট ডিজাইন করতে পারেন। AI এজেন্টে মেটাকগনিশনের আকর্ষণীয় জগৎ আরও ভালোভাবে জানতে অতিরিক্ত সংস্থানগুলো ব্যবহার করুন।

### মেটাকগনিশন ডিজাইন প্যাটার্ন সম্পর্কে আরও প্রশ্ন আছে?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-এ যোগ দিন, অন্যান্য শিক্ষার্থীর সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং AI এজেন্ট-সম্পর্কিত প্রশ্নের উত্তর পেতে।

## আগের পাঠ

[মাল্টি-এজেন্ট ডিজাইন প্যাটার্ন](../08-multi-agent/README.md)

## পরবর্তী পাঠ

[প্রোডাকশনে AI এজেন্ট](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->