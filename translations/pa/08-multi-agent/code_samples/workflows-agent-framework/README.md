# Microsoft Agent Framework Workflow ਨਾਲ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

ਇਹ ਟਿਊਟੋਰਿਅਲ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਸਮਝਣ ਅਤੇ ਬਣਾਉਣ ਵਿੱਚ ਤੁਹਾਡੀ ਰਹਿਨੁਮਾਈ ਕਰੇਗਾ। ਅਸੀਂ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੇ ਮੂਲ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ ਕਰਾਂਗੇ, ਫਰੇਮਵਰਕ ਦੇ Workflow ਕੰਪੋਨੈਂਟ ਦੀ ਆਰਕੀਟੈਕਚਰ ਨੂੰ ਸਮਝਾਂਗੇ, ਅਤੇ ਵੱਖ-ਵੱਖ ਵਰਕਫਲੋ ਪੈਟਰਨਾਂ ਲਈ Python ਅਤੇ .NET ਦੋਵਾਂ ਵਿੱਚ ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਵੇਖਾਂਗੇ।

### ਕੰਡੀਸ਼ਨਲ ਵਰਕਫਲੋ ਲਈ Microsoft Foundry ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ

Lesson 8 ਦੇ ਕੰਡੀਸ਼ਨਲ ਵਰਕਫਲੋ ਲਈ ਅਜਿਹਾ deployment ਵਾਲਾ Foundry ਪ੍ਰੋਜੈਕਟ ਲੋੜੀਂਦਾ ਹੈ ਜੋ Responses API, structured output ਅਤੇ ਨਮੂਨੇ ਦੇ ਬਿਲਟ-ਇਨ ਟੂਲਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ। ਇਸ ਲਈ ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਜੁੜਿਆ ਭੁਗਤਾਨ-ਯੋਗ **Grounding with Bing Search** ਸਰੋਤ ਵੀ ਲੋੜੀਂਦਾ ਹੈ। ਸਾਈਨ-ਇਨ ਕੀਤੀ ਪਛਾਣ ਕੋਲ ਪ੍ਰੋਜੈਕਟ ਉੱਤੇ **Foundry User** ਭੂਮਿਕਾ ਅਤੇ Bing ਕਨੈਕਸ਼ਨ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਕਨੈਕਸ਼ਨ ਬਣਾਉਣ ਜਾਂ ਬਦਲਣ ਲਈ **Foundry Project Manager** ਵਾਲੇ ਪ੍ਰੋਜੈਕਟ ਪ੍ਰਸ਼ਾਸਕ ਨੂੰ ਕਹੋ। Azure ਵਿੱਚ ਸਾਈਨ-ਇਨ ਅਤੇ ਕਨੈਕਸ਼ਨ ਸੈੱਟਅੱਪ ਲਈ [Course Setup](../../../00-course-setup/README.md) ਦੀ ਪਾਲਣਾ ਕਰੋ।

## 1\. ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਨੂੰ ਸਮਝਣਾ

AI Agent ਇੱਕ ਅਜਿਹਾ ਸਿਸਟਮ ਹੈ ਜੋ ਮਿਆਰੀ Large Language Model (LLM) ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਤੋਂ ਅੱਗੇ ਜਾਂਦਾ ਹੈ। ਇਹ ਆਪਣੇ ਵਾਤਾਵਰਨ ਨੂੰ ਸਮਝ ਸਕਦਾ ਹੈ, ਫ਼ੈਸਲੇ ਲੈ ਸਕਦਾ ਹੈ ਅਤੇ ਖ਼ਾਸ ਟੀਚੇ ਹਾਸਲ ਕਰਨ ਲਈ ਕਾਰਵਾਈਆਂ ਕਰ ਸਕਦਾ ਹੈ। ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ ਵਿੱਚ ਅਜਿਹੇ ਕਈ ਏਜੰਟ ਕਿਸੇ ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਕਰਨ ਲਈ ਮਿਲ ਕੇ ਕੰਮ ਕਰਦੇ ਹਨ, ਜਿਸਨੂੰ ਇਕੱਲੇ ਏਜੰਟ ਲਈ ਸੰਭਾਲਣਾ ਔਖਾ ਜਾਂ ਅਸੰਭਵ ਹੋ ਸਕਦਾ ਹੈ।

### ਆਮ ਐਪਲੀਕੇਸ਼ਨ ਦ੍ਰਿਸ਼

  * **ਗੁੰਝਲਦਾਰ ਸਮੱਸਿਆ ਹੱਲ ਕਰਨਾ**: ਕਿਸੇ ਵੱਡੇ ਕੰਮ (ਉਦਾਹਰਨ ਲਈ, ਕੰਪਨੀ-ਪੱਧਰੀ ਸਮਾਗਮ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣਾ) ਨੂੰ ਛੋਟੇ ਉਪ-ਕੰਮਾਂ ਵਿੱਚ ਵੰਡਣਾ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਵਿਸ਼ੇਸ਼ ਏਜੰਟ ਸੰਭਾਲਦੇ ਹਨ (ਉਦਾਹਰਨ ਲਈ, ਬਜਟ ਏਜੰਟ, ਲੌਜਿਸਟਿਕਸ ਏਜੰਟ, ਮਾਰਕੀਟਿੰਗ ਏਜੰਟ)।
  * **ਵਰਚੁਅਲ ਅਸਿਸਟੈਂਟ**: ਇੱਕ ਮੁੱਖ ਅਸਿਸਟੈਂਟ ਏਜੰਟ ਵੱਲੋਂ ਸਮਾਂ-ਸੂਚੀ ਬਣਾਉਣ, ਖੋਜ ਅਤੇ ਬੁਕਿੰਗ ਵਰਗੇ ਕੰਮ ਹੋਰ ਵਿਸ਼ੇਸ਼ ਏਜੰਟਾਂ ਨੂੰ ਸੌਂਪਣਾ।
  * **ਸਵੈਚਾਲਿਤ ਸਮੱਗਰੀ ਬਣਾਉਣਾ**: ਅਜਿਹਾ ਵਰਕਫਲੋ ਜਿਸ ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਸਮੱਗਰੀ ਦਾ ਖ਼ਾਕਾ ਬਣਾਉਂਦਾ ਹੈ, ਦੂਜਾ ਉਸਦੀ ਸ਼ੁੱਧਤਾ ਅਤੇ ਲਹਿਜ਼ੇ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ ਤੀਜਾ ਉਸਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।

### ਮਲਟੀ-ਏਜੰਟ ਪੈਟਰਨ

ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਨੂੰ ਕਈ ਪੈਟਰਨਾਂ ਵਿੱਚ ਵਿਵਸਥਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਜੋ ਇਹ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ ਕਿ ਉਹ ਆਪਸ ਵਿੱਚ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ:

  * **ਕ੍ਰਮਵਾਰ**: ਏਜੰਟ ਪਹਿਲਾਂ ਤੋਂ ਤੈਅ ਕੀਤੇ ਕ੍ਰਮ ਵਿੱਚ ਕੰਮ ਕਰਦੇ ਹਨ, ਜਿਵੇਂ ਅਸੈਂਬਲੀ ਲਾਈਨ। ਇੱਕ ਏਜੰਟ ਦਾ ਆਉਟਪੁੱਟ ਅਗਲੇ ਏਜੰਟ ਲਈ ਇਨਪੁੱਟ ਬਣ ਜਾਂਦਾ ਹੈ।
  * **ਸਮਕਾਲੀ**: ਏਜੰਟ ਕਿਸੇ ਕੰਮ ਦੇ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਉੱਤੇ ਸਮਾਂਤਰ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਅੰਤ ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੇ ਨਤੀਜੇ ਇਕੱਠੇ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।
  * **ਕੰਡੀਸ਼ਨਲ**: ਵਰਕਫਲੋ ਕਿਸੇ ਏਜੰਟ ਦੇ ਆਉਟਪੁੱਟ ਦੇ ਆਧਾਰ 'ਤੇ ਵੱਖ-ਵੱਖ ਰਾਹਾਂ ਉੱਤੇ ਅੱਗੇ ਵਧਦਾ ਹੈ, ਜੋ if-then-else ਸਟੇਟਮੈਂਟ ਵਰਗਾ ਹੈ।

## 2\. Microsoft Agent Framework Workflow ਆਰਕੀਟੈਕਚਰ

Agent Framework ਦਾ ਵਰਕਫਲੋ ਸਿਸਟਮ ਇੱਕ ਉੱਨਤ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਇੰਜਣ ਹੈ, ਜਿਸਨੂੰ ਕਈ ਏਜੰਟਾਂ ਦਰਮਿਆਨ ਗੁੰਝਲਦਾਰ ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਸੰਭਾਲਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਇਹ ਗ੍ਰਾਫ਼-ਆਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ ਉੱਤੇ ਬਣਿਆ ਹੈ, ਜੋ [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) ਵਰਤਦਾ ਹੈ; ਇਸ ਵਿੱਚ ਪ੍ਰੋਸੈਸਿੰਗ ਸਮਕਾਲੀ ਕਦਮਾਂ ਵਿੱਚ ਹੁੰਦੀ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ "ਸੁਪਰਸਟੈਪ" ਕਿਹਾ ਜਾਂਦਾ ਹੈ।

### ਮੁੱਖ ਕੰਪੋਨੈਂਟ

ਆਰਕੀਟੈਕਚਰ ਦੇ ਤਿੰਨ ਮੁੱਖ ਹਿੱਸੇ ਹਨ:

1.  **ਐਗਜ਼ੀਕਿਊਟਰ**: ਇਹ ਬੁਨਿਆਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਇਕਾਈਆਂ ਹਨ। ਸਾਡੀਆਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ, `Agent` ਇੱਕ ਕਿਸਮ ਦਾ ਐਗਜ਼ੀਕਿਊਟਰ ਹੈ। ਹਰ ਐਗਜ਼ੀਕਿਊਟਰ ਵਿੱਚ ਕਈ ਸੁਨੇਹਾ ਹੈਂਡਲਰ ਹੋ ਸਕਦੇ ਹਨ, ਜੋ ਪ੍ਰਾਪਤ ਹੋਏ ਸੁਨੇਹੇ ਦੀ ਕਿਸਮ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਆਪ ਚਲਾਏ ਜਾਂਦੇ ਹਨ।
2.  **ਐਜ**: ਇਹ ਉਹ ਰਾਹ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਰਾਹੀਂ ਸੁਨੇਹੇ ਐਗਜ਼ੀਕਿਊਟਰਾਂ ਵਿਚਕਾਰ ਜਾਂਦੇ ਹਨ। ਐਜ ਵਿੱਚ ਸ਼ਰਤਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਵਰਕਫਲੋ ਗ੍ਰਾਫ਼ ਰਾਹੀਂ ਜਾਣਕਾਰੀ ਨੂੰ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਭੇਜਿਆ ਜਾ ਸਕਦਾ ਹੈ।
3.  **ਵਰਕਫਲੋ**: ਇਹ ਕੰਪੋਨੈਂਟ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਦਾ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ ਅਤੇ ਐਗਜ਼ੀਕਿਊਟਰਾਂ, ਐਜਾਂ ਅਤੇ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਦੇ ਸਮੁੱਚੇ ਪ੍ਰਵਾਹ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਸੁਨੇਹਿਆਂ ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਸਹੀ ਕ੍ਰਮ ਵਿੱਚ ਹੋਵੇ ਅਤੇ ਨਿਰੀਖਣਯੋਗਤਾ ਲਈ ਇਵੈਂਟਾਂ ਨੂੰ ਸਟ੍ਰੀਮ ਕਰਦਾ ਹੈ।

*ਵਰਕਫਲੋ ਸਿਸਟਮ ਦੇ ਮੁੱਖ ਕੰਪੋਨੈਂਟ ਦਰਸਾਉਂਦਾ ਚਿੱਤਰ।*

ਇਹ ਬਣਤਰ ਕ੍ਰਮਵਾਰ ਚੇਨਾਂ, ਸਮਾਂਤਰ ਪ੍ਰੋਸੈਸਿੰਗ ਲਈ ਫੈਨ-ਆਉਟ/ਫੈਨ-ਇਨ ਅਤੇ ਕੰਡੀਸ਼ਨਲ ਪ੍ਰਵਾਹਾਂ ਲਈ switch-case ਤਰਕ ਵਰਗੇ ਬੁਨਿਆਦੀ ਪੈਟਰਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਜ਼ਬੂਤ ਅਤੇ ਸਕੇਲ ਕਰਨ ਯੋਗ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੀ ਹੈ।

## 3\. ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਅਤੇ ਕੋਡ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਹੁਣ ਆਓ ਵੇਖੀਏ ਕਿ ਫਰੇਮਵਰਕ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵੱਖ-ਵੱਖ ਵਰਕਫਲੋ ਪੈਟਰਨ ਕਿਵੇਂ ਲਾਗੂ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। ਹਰ ਉਦਾਹਰਨ ਲਈ ਅਸੀਂ Python ਅਤੇ .NET ਦੋਵਾਂ ਦਾ ਕੋਡ ਵੇਖਾਂਗੇ।

### ਕੇਸ 1: ਬੁਨਿਆਦੀ ਕ੍ਰਮਵਾਰ ਵਰਕਫਲੋ

ਇਹ ਸਭ ਤੋਂ ਸੌਖਾ ਪੈਟਰਨ ਹੈ, ਜਿਸ ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਦਾ ਆਉਟਪੁੱਟ ਸਿੱਧਾ ਦੂਜੇ ਏਜੰਟ ਨੂੰ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। ਸਾਡੇ ਦ੍ਰਿਸ਼ ਵਿੱਚ, ਹੋਟਲ ਦਾ `FrontDesk` ਏਜੰਟ ਯਾਤਰਾ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ, ਜਿਸਦੀ ਸਮੀਖਿਆ ਫਿਰ `Concierge` ਏਜੰਟ ਕਰਦਾ ਹੈ।

*ਮੁੱਢਲੇ FrontDesk -\> Concierge ਵਰਕਫਲੋ ਦਾ ਚਿੱਤਰ।*

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯਾਤਰੀ ਪੈਰਿਸ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਮੰਗਦਾ ਹੈ।

1.  `FrontDesk` ਏਜੰਟ, ਜਿਸਨੂੰ ਸੰਖੇਪ ਜਵਾਬ ਦੇਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ, Louvre Museum ਜਾਣ ਦਾ ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ।
2.  `Concierge` ਏਜੰਟ, ਜੋ ਅਸਲੀ ਅਨੁਭਵਾਂ ਨੂੰ ਤਰਜੀਹ ਦਿੰਦਾ ਹੈ, ਇਹ ਸੁਝਾਅ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। ਉਹ ਸਿਫ਼ਾਰਸ਼ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ ਹੋਰ ਸਥਾਨਕ, ਘੱਟ ਸੈਲਾਨੀ-ਕੇਂਦਰਿਤ ਵਿਕਲਪ ਦਾ ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ।

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

Python ਉਦਾਹਰਨ ਵਿੱਚ, ਅਸੀਂ ਪਹਿਲਾਂ ਦੋਵੇਂ ਏਜੰਟਾਂ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਅਤੇ ਬਣਾਉਂਦੇ ਹਾਂ, ਹਰ ਇੱਕ ਲਈ ਖ਼ਾਸ ਹਦਾਇਤਾਂ ਹੁੰਦੀਆਂ ਹਨ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

ਅੱਗੇ, ਗ੍ਰਾਫ਼ ਬਣਾਉਣ ਲਈ `WorkflowBuilder` ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। `front_desk_agent` ਨੂੰ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਵਜੋਂ ਸੈੱਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸਦੇ ਆਉਟਪੁੱਟ ਨੂੰ `reviewer_agent` ਨਾਲ ਜੋੜਨ ਲਈ ਇੱਕ ਐਜ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

ਅੰਤ ਵਿੱਚ, ਸ਼ੁਰੂਆਤੀ ਯੂਜ਼ਰ ਪ੍ਰੋਂਪਟ ਨਾਲ ਵਰਕਫਲੋ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਲਾਗੂਕਰਨ ਵੀ ਲਗਭਗ ਇਸੇ ਤਰਕ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ। ਪਹਿਲਾਂ, ਏਜੰਟਾਂ ਦੇ ਨਾਂ ਅਤੇ ਹਦਾਇਤਾਂ ਲਈ ਕੌਂਸਟੈਂਟ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ਏਜੰਟ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਤੋਂ ਮਿਲੇ ਇੱਕ ਮਾਡਲ-ਆਧਾਰਿਤ Responses ਕਲਾਇੰਟ ਨੂੰ ਸਾਂਝਾ ਕਰਦੇ ਹਨ। `WorkflowBuilder` ਫਰੰਟ-ਡੈਸਕ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਸਮੀਖਿਅਕ ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

ਫਿਰ ਵਰਕਫਲੋ ਯੂਜ਼ਰ ਦੇ ਸੁਨੇਹੇ ਨਾਲ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜੇ ਸਟ੍ਰੀਮ ਰਾਹੀਂ ਵਾਪਸ ਭੇਜੇ ਜਾਂਦੇ ਹਨ।

### ਕੇਸ 2: ਬਹੁ-ਪੜਾਅ ਕ੍ਰਮਵਾਰ ਵਰਕਫਲੋ

ਇਹ ਪੈਟਰਨ ਹੋਰ ਏਜੰਟ ਸ਼ਾਮਲ ਕਰਕੇ ਬੁਨਿਆਦੀ ਕ੍ਰਮ ਨੂੰ ਵਧਾਉਂਦਾ ਹੈ। ਇਹ ਉਹਨਾਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਲਈ ਆਦਰਸ਼ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸੁਧਾਰ ਜਾਂ ਰੂਪਾਂਤਰਨ ਦੇ ਕਈ ਪੜਾਅ ਲੋੜੀਂਦੇ ਹਨ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯੂਜ਼ਰ ਲਿਵਿੰਗ ਰੂਮ ਦੀ ਤਸਵੀਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਫਰਨੀਚਰ ਦਾ ਕੋਟ ਮੰਗਦਾ ਹੈ।

1.  **Sales-Agent**: ਤਸਵੀਰ ਵਿੱਚ ਫਰਨੀਚਰ ਦੀਆਂ ਚੀਜ਼ਾਂ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ ਅਤੇ ਇੱਕ ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ।
2.  **Price-Agent**: ਚੀਜ਼ਾਂ ਦੀ ਸੂਚੀ ਲੈ ਕੇ, ਬਜਟ, ਦਰਮਿਆਨੀ ਕੀਮਤ ਅਤੇ ਪ੍ਰੀਮੀਅਮ ਵਿਕਲਪਾਂ ਸਮੇਤ ਕੀਮਤਾਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਵੇਰਵਾ ਦਿੰਦਾ ਹੈ।
3.  **Quote-Agent**: ਕੀਮਤਾਂ ਵਾਲੀ ਸੂਚੀ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸਨੂੰ Markdown ਵਿੱਚ ਰਸਮੀ ਕੋਟ ਦਸਤਾਵੇਜ਼ ਦੇ ਰੂਪ ਵਿੱਚ ਤਿਆਰ ਕਰਦਾ ਹੈ।

*Sales -\> Price -\> Quote ਵਰਕਫਲੋ ਦਾ ਚਿੱਤਰ।*

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਤਿੰਨ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਗਏ ਹਨ ਅਤੇ ਹਰ ਇੱਕ ਦੀ ਵਿਸ਼ੇਸ਼ ਭੂਮਿਕਾ ਹੈ। ਚੇਨ ਬਣਾਉਣ ਲਈ `add_edge` ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵਰਕਫਲੋ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ: `sales_agent` -\> `price_agent` -\> `quote_agent`।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ਇਨਪੁੱਟ ਇੱਕ `ChatMessage` ਹੈ, ਜਿਸ ਵਿੱਚ ਟੈਕਸਟ ਅਤੇ ਤਸਵੀਰ ਦਾ URI ਦੋਵੇਂ ਸ਼ਾਮਲ ਹਨ। ਫਰੇਮਵਰਕ ਲੜੀ ਵਿੱਚ ਹਰ ਏਜੰਟ ਦਾ ਆਉਟਪੁੱਟ ਅਗਲੇ ਏਜੰਟ ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ, ਜਦ ਤੱਕ ਅੰਤਿਮ ਕੋਟ ਤਿਆਰ ਨਹੀਂ ਹੋ ਜਾਂਦਾ।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਉਦਾਹਰਨ Python ਵਾਲੇ ਰੂਪ ਵਰਗੀ ਹੀ ਹੈ। ਤਿੰਨ ਏਜੰਟ (`salesAgent`, `priceAgent`, `quoteAgent`) ਬਣਾਏ ਜਾਂਦੇ ਹਨ। `WorkflowBuilder` ਉਨ੍ਹਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਜੋੜਦਾ ਹੈ।

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ਯੂਜ਼ਰ ਦਾ ਸੁਨੇਹਾ ਤਸਵੀਰ ਦੇ ਡੇਟਾ (ਬਾਈਟਾਂ ਵਜੋਂ) ਅਤੇ ਟੈਕਸਟ ਪ੍ਰੋਂਪਟ ਦੋਵਾਂ ਨਾਲ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ। `InProcessExecution.RunStreamingAsync` ਵਿਧੀ ਵਰਕਫਲੋ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ ਅਤੇ ਸਟ੍ਰੀਮ ਤੋਂ ਅੰਤਿਮ ਆਉਟਪੁੱਟ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

### ਕੇਸ 3: ਸਮਕਾਲੀ ਵਰਕਫਲੋ

ਇਹ ਪੈਟਰਨ ਉਦੋਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਸਮਾਂ ਬਚਾਉਣ ਲਈ ਕੰਮ ਇੱਕੋ ਵੇਲੇ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹੋਣ। ਇਸ ਵਿੱਚ ਕਈ ਏਜੰਟਾਂ ਤੱਕ "ਫੈਨ-ਆਉਟ" ਕਰਨਾ ਅਤੇ ਨਤੀਜਿਆਂ ਨੂੰ ਇਕੱਠਾ ਕਰਨ ਲਈ "ਫੈਨ-ਇਨ" ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯੂਜ਼ਰ ਸੀਐਟਲ ਦੀ ਯਾਤਰਾ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਲਈ ਕਹਿੰਦਾ ਹੈ।

1.  **ਡਿਸਪੈਚਰ (ਫੈਨ-ਆਉਟ)**: ਯੂਜ਼ਰ ਦੀ ਬੇਨਤੀ ਇੱਕੋ ਵੇਲੇ ਦੋ ਏਜੰਟਾਂ ਨੂੰ ਭੇਜੀ ਜਾਂਦੀ ਹੈ।
2.  **Researcher-Agent**: ਦਸੰਬਰ ਵਿੱਚ ਸੀਐਟਲ ਦੀ ਯਾਤਰਾ ਲਈ ਆਕਰਸ਼ਣਾਂ, ਮੌਸਮ ਅਤੇ ਮਹੱਤਵਪੂਰਨ ਗੱਲਾਂ ਦੀ ਖੋਜ ਕਰਦਾ ਹੈ।
3.  **Plan-Agent**: ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਦਿਨ-ਬ-ਦਿਨ ਦੀ ਵਿਸਤ੍ਰਿਤ ਯਾਤਰਾ-ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ।
4.  **ਐਗਰੀਗੇਟਰ (ਫੈਨ-ਇਨ)**: ਖੋਜਕਰਤਾ ਅਤੇ ਯੋਜਨਾਕਾਰ ਦੋਵਾਂ ਦੇ ਆਉਟਪੁੱਟ ਇਕੱਠੇ ਕਰਕੇ ਅੰਤਿਮ ਨਤੀਜੇ ਵਜੋਂ ਪੇਸ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

*ਸਮਕਾਲੀ Researcher ਅਤੇ Planner ਵਰਕਫਲੋ ਦਾ ਚਿੱਤਰ।*

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਨੋਟਬੁੱਕ ਇੱਕ `InputDispatcher` ਐਗਜ਼ੀਕਿਊਟਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕੋ ਬੇਨਤੀ ਦੋਵਾਂ ਏਜੰਟਾਂ ਨੂੰ ਭੇਜਦੀ ਹੈ। ਫਿਰ `WorkflowBuilder` ਉਸ ਸੁਨੇਹੇ ਨੂੰ ਦੋਵਾਂ ਏਜੰਟਾਂ ਤੱਕ ਫੈਲਾਉਂਦਾ ਹੈ ਅਤੇ ਉਨ੍ਹਾਂ ਦੋਵਾਂ ਨੂੰ ਆਉਟਪੁੱਟ ਐਗਜ਼ੀਕਿਊਟਰ ਵਜੋਂ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

ਦੋਵੇਂ ਏਜੰਟ ਮੂਲ ਬੇਨਤੀ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ। ਯੋਜਨਾਕਾਰ ਉਸ ਬੇਨਤੀ ਤੋਂ ਯਾਤਰਾ-ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ; ਇਸ ਗ੍ਰਾਫ਼ ਵਿੱਚ ਉਹ ਖੋਜਕਰਤਾ ਦਾ ਜਵਾਬ ਵਰਤ ਨਹੀਂ ਸਕਦਾ। ਵਰਕਫਲੋ ਦੇ ਆਉਟਪੁੱਟ ਇਵੈਂਟ ਸਟ੍ਰੀਮ ਕਰੋ ਤਾਂ ਜੋ ਹਰ ਜਵਾਬ ਨੂੰ ਉਸਦੇ `event.executor_id` ਨਾਲ ਲੇਬਲ ਕੀਤਾ ਜਾ ਸਕੇ; ਪੂਰਾ ਹੋਣ ਦਾ ਕ੍ਰਮ ਬਦਲ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਜਵਾਬ ਦੀ ਸਥਿਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਕੋਈ ਅਰਥ ਨਾ ਕੱਢੋ।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ਜੇ ਯੋਜਨਾਕਾਰ ਨੂੰ ਖੋਜਕਰਤਾ ਦੇ ਨਤੀਜੇ ਵਰਤਣੇ ਲਾਜ਼ਮੀ ਹੋਣ, ਤਾਂ ਫੈਨ-ਆਉਟ ਦੀ ਥਾਂ ਕ੍ਰਮਵਾਰ ਐਜ ਵਰਤੋ:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ਕ੍ਰਮਵਾਰ ਗ੍ਰਾਫ਼ ਯੋਜਨਾਕਾਰ ਦੇ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਖੋਜਕਰਤਾ ਦਾ ਆਉਟਪੁੱਟ ਉਸ ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ। ਇਸ ਪੈਟਰਨ ਲਈ [ਕ੍ਰਮਵਾਰ ਵਰਕਫਲੋ ਦੀ ਉਦਾਹਰਨ](#case-2-multi-step-sequential-workflow) ਵੇਖੋ।

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਵਿੱਚ, ਇਸ ਪੈਟਰਨ ਲਈ ਵਧੇਰੇ ਸਪਸ਼ਟ ਪਰਿਭਾਸ਼ਾ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਫੈਨ-ਆਉਟ ਅਤੇ ਫੈਨ-ਇਨ ਤਰਕ ਸੰਭਾਲਣ ਲਈ ਕਸਟਮ ਐਗਜ਼ੀਕਿਊਟਰ (`ConcurrentStartExecutor` ਅਤੇ `ConcurrentAggregationExecutor`) ਬਣਾਏ ਜਾਂਦੇ ਹਨ।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

ਫਿਰ `WorkflowBuilder` ਇਨ੍ਹਾਂ ਕਸਟਮ ਐਗਜ਼ੀਕਿਊਟਰਾਂ ਅਤੇ ਏਜੰਟਾਂ ਨਾਲ ਗ੍ਰਾਫ਼ ਬਣਾਉਣ ਲਈ `AddFanOutEdge` ਅਤੇ `AddFanInBarrierEdge` ਵਰਤਦਾ ਹੈ।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ਕੇਸ 4: ਕੰਡੀਸ਼ਨਲ ਵਰਕਫਲੋ

ਕੰਡੀਸ਼ਨਲ ਵਰਕਫਲੋ ਸ਼ਾਖਾਬੰਦੀ ਵਾਲਾ ਤਰਕ ਪੇਸ਼ ਕਰਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਸਿਸਟਮ ਵਿਚਕਾਰਲੇ ਨਤੀਜਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਵੱਖ-ਵੱਖ ਰਾਹਾਂ ਉੱਤੇ ਅੱਗੇ ਵਧ ਸਕਦਾ ਹੈ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇਹ ਵਰਕਫਲੋ ਤਕਨੀਕੀ ਟਿਊਟੋਰਿਅਲ ਬਣਾਉਣ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰਦਾ ਹੈ।

1.  **Evangelist-Agent**: ਦਿੱਤੀ ਰੂਪਰੇਖਾ ਅਤੇ URL ਦੇ ਆਧਾਰ 'ਤੇ ਟਿਊਟੋਰਿਅਲ ਦਾ ਖ਼ਾਕਾ ਲਿਖਦਾ ਹੈ।
2.  **ContentReviewer-Agent**: ਖ਼ਾਕੇ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ। ਇਹ ਜਾਂਚਦਾ ਹੈ ਕਿ ਸ਼ਬਦ-ਗਿਣਤੀ 200 ਸ਼ਬਦਾਂ ਤੋਂ ਵੱਧ ਹੈ ਜਾਂ ਨਹੀਂ।
3.  **ਕੰਡੀਸ਼ਨਲ ਸ਼ਾਖਾ**:
      * **ਜੇ ਮਨਜ਼ੂਰ ਹੋਵੇ (`Yes`)**: ਵਰਕਫਲੋ `Publisher-Agent` ਵੱਲ ਅੱਗੇ ਵਧਦਾ ਹੈ।
      * **ਜੇ ਰੱਦ ਹੋਵੇ (`No`)**: ਵਰਕਫਲੋ ਰੁਕ ਜਾਂਦਾ ਹੈ ਅਤੇ ਰੱਦ ਕਰਨ ਦਾ ਕਾਰਨ ਆਉਟਪੁੱਟ ਕਰਦਾ ਹੈ।
4.  **Publisher-Agent**: ਜੇ ਖ਼ਾਕਾ ਮਨਜ਼ੂਰ ਹੋ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਇਹ ਏਜੰਟ ਸਮੱਗਰੀ ਨੂੰ Markdown ਫ਼ਾਈਲ ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਕਰਦਾ ਹੈ।

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਇਹ ਉਦਾਹਰਨ ਕੰਡੀਸ਼ਨਲ ਤਰਕ ਲਾਗੂ ਕਰਨ ਲਈ ਇੱਕ ਕਸਟਮ ਫੰਕਸ਼ਨ, `select_targets`, ਵਰਤਦੀ ਹੈ। ਇਹ ਫੰਕਸ਼ਨ `add_multi_selection_edge_group` ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਮੀਖਿਅਕ ਦੇ ਆਉਟਪੁੱਟ ਵਿਚਲੇ `review_result` ਫੀਲਡ ਦੇ ਆਧਾਰ 'ਤੇ ਵਰਕਫਲੋ ਨੂੰ ਦਿਸ਼ਾ ਦਿੰਦਾ ਹੈ।

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

`to_reviewer_result` ਵਰਗੇ ਕਸਟਮ ਐਗਜ਼ੀਕਿਊਟਰ ਏਜੰਟਾਂ ਦੇ JSON ਆਉਟਪੁੱਟ ਨੂੰ ਪਾਰਸ ਕਰਨ ਅਤੇ ਉਸਨੂੰ ਮਜ਼ਬੂਤ ਕਿਸਮ-ਨਿਰਧਾਰਤ ਆਬਜੈਕਟਾਂ ਵਿੱਚ ਬਦਲਣ ਲਈ ਵਰਤੇ ਜਾਂਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੀ ਚੋਣ ਫੰਕਸ਼ਨ ਜਾਂਚ ਕਰ ਸਕਦਾ ਹੈ।

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਵਿੱਚ, ਖ਼ਾਕਾ-ਲੇਖਕ ਪ੍ਰੋਜੈਕਟ ਦੇ Grounding with Bing Search ਕਨੈਕਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਸਮੀਖਿਅਕ ਦਾ ਸੰਰਚਿਤ ਜਵਾਬ `ReviewResult` ਬਣ ਜਾਂਦਾ ਹੈ; ਟਾਈਪ ਕੀਤੀਆਂ ਐਜ ਸ਼ਰਤਾਂ Code Interpreter ਪ੍ਰਕਾਸ਼ਕ ਜਾਂ ਸੋਧ ਸੂਚਨਾ ਵਿੱਚੋਂ ਚੋਣ ਕਰਦੀਆਂ ਹਨ।

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

ਸਿਰਫ਼ `Yes` ਹੀ `publishExecutor` ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ; `No` ਕਾਰਨ ਅਤੇ ਖ਼ਾਕਾ ਸੋਧ ਲਈ ਵਾਪਸ ਭੇਜਦਾ ਹੈ। ਸਮੀਖਿਆ ਐਗਜ਼ੀਕਿਊਟਰ ਕਿਸੇ ਹੋਰ ਮੁੱਲ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ।

## ਸਿੱਟਾ

Microsoft Agent Framework Workflow ਗੁੰਝਲਦਾਰ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੇ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਲਈ ਇੱਕ ਮਜ਼ਬੂਤ ਅਤੇ ਲਚਕਦਾਰ ਬੁਨਿਆਦ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਇਸਦੇ ਗ੍ਰਾਫ਼-ਆਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ ਅਤੇ ਮੁੱਖ ਕੰਪੋਨੈਂਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਡਿਵੈਲਪਰ Python ਅਤੇ .NET ਦੋਵਾਂ ਵਿੱਚ ਉੱਨਤ ਵਰਕਫਲੋ ਡਿਜ਼ਾਈਨ ਅਤੇ ਲਾਗੂ ਕਰ ਸਕਦੇ ਹਨ। ਭਾਵੇਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਸਧਾਰਨ ਕ੍ਰਮਵਾਰ ਪ੍ਰੋਸੈਸਿੰਗ, ਸਮਾਂਤਰ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਜਾਂ ਗਤੀਸ਼ੀਲ ਕੰਡੀਸ਼ਨਲ ਤਰਕ ਦੀ ਲੋੜ ਹੋਵੇ, ਫਰੇਮਵਰਕ ਸ਼ਕਤੀਸ਼ਾਲੀ, ਸਕੇਲ ਕਰਨ ਯੋਗ ਅਤੇ ਟਾਈਪ-ਸੁਰੱਖਿਅਤ AI-ਆਧਾਰਿਤ ਹੱਲ ਬਣਾਉਣ ਲਈ ਟੂਲ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->