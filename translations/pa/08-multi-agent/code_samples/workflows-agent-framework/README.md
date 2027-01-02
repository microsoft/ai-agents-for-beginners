# Microsoft Agent Framework Workflow ਨਾਲ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

ਇਹ ਟਿਊਟੋਰਿਅਲ ਤੁਹਾਨੂੰ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਸਮਝਣ ਅਤੇ ਬਣਾਉਣ ਬਾਰੇ ਜਾਣੂ ਕਰਵਾਏਗਾ। ਅਸੀਂ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ ਕਰਾਂਗੇ, ਫਰੇਮਵਰਕ ਦੇ Workflow ਕੰਪੋਨੈਂਟ ਦੀ ਆਰਕੀਟੈਕਚਰ ਨੂੰ ਸਮਝਾਂਗੇ, ਅਤੇ ਵੱਖ-ਵੱਖ workflow ਪੈਟਰਨਾਂ ਲਈ Python ਅਤੇ .NET ਵਿੱਚ ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਵੇਖਾਂਗੇ।

### ਕੰਡੀਸ਼ਨਲ workflow ਲਈ Microsoft Foundry ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ

Lesson 8 ਦੇ ਕੰਡੀਸ਼ਨਲ workflow ਲਈ ਅਜਿਹਾ deployment ਵਾਲਾ Foundry ਪ੍ਰੋਜੈਕਟ ਲੋੜੀਂਦਾ ਹੈ ਜੋ Responses API, structured output ਅਤੇ ਸੈਂਪਲ ਦੇ ਬਿਲਟ-ਇਨ ਟੂਲਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ। ਇਸ ਲਈ ਭੁਗਤਾਨਯੋਗ **Bing Search ਨਾਲ Grounding** ਸਰੋਤ ਵੀ ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਜੁੜਿਆ ਹੋਣਾ ਲੋੜੀਂਦਾ ਹੈ। ਸਾਈਨ-ਇਨ ਕੀਤੀ ਪਛਾਣ ਕੋਲ **Foundry User** ਪ੍ਰੋਜੈਕਟ ਉੱਤੇ ਭੂਮਿਕਾ ਅਤੇ Bing ਕਨੈਕਸ਼ਨ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਕਨੈਕਸ਼ਨ ਬਣਾਉਣ ਜਾਂ ਬਦਲਣ ਲਈ **Foundry Project Manager** ਭੂਮਿਕਾ ਵਾਲੇ ਪ੍ਰੋਜੈਕਟ ਪ੍ਰਸ਼ਾਸਕ ਨੂੰ ਕਹੋ। Azure ਸਾਈਨ-ਇਨ ਅਤੇ ਕਨੈਕਸ਼ਨ ਸੈੱਟਅੱਪ ਲਈ [ਕੋਰਸ ਸੈੱਟਅੱਪ](../../../00-course-setup/README.md) ਦੀ ਪਾਲਣਾ ਕਰੋ।

## 1\. ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਨੂੰ ਸਮਝਣਾ

AI Agent ਇੱਕ ਅਜਿਹਾ ਸਿਸਟਮ ਹੈ ਜੋ ਇੱਕ ਮਿਆਰੀ Large Language Model (LLM)ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਤੋਂ ਅੱਗੇ ਜਾਂਦਾ ਹੈ। ਇਹ ਆਪਣੇ ਵਾਤਾਵਰਣ ਨੂੰ ਸਮਝ ਸਕਦਾ ਹੈ, ਫ਼ੈਸਲੇ ਲੈ ਸਕਦਾ ਹੈ ਅਤੇ ਖਾਸ ਟੀਚੇ ਹਾਸਲ ਕਰਨ ਲਈ ਕਾਰਵਾਈਆਂ ਕਰ ਸਕਦਾ ਹੈ। ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ ਵਿੱਚ ਕਈ ਏਜੰਟ ਮਿਲ ਕੇ ਅਜਿਹੀ ਸਮੱਸਿਆ ਹੱਲ ਕਰਦੇ ਹਨ ਜਿਸਨੂੰ ਇਕੱਲੇ ਏਜੰਟ ਲਈ ਹੱਲ ਕਰਨਾ ਔਖਾ ਜਾਂ ਅਸੰਭਵ ਹੋਵੇ।

### ਆਮ ਐਪਲੀਕੇਸ਼ਨ ਦ੍ਰਿਸ਼

  * **ਗੁੰਝਲਦਾਰ ਸਮੱਸਿਆ ਹੱਲ**: ਕਿਸੇ ਵੱਡੇ ਕੰਮ ਨੂੰ ਛੋਟੇ ਉਪ-ਕੰਮਾਂ ਵਿੱਚ ਵੰਡਣਾ (ਉਦਾਹਰਨ ਵਜੋਂ, ਕੰਪਨੀ-ਪੱਧਰੀ ਸਮਾਗਮ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣਾ) ਜਿਨ੍ਹਾਂ ਨੂੰ ਵਿਸ਼ੇਸ਼ ਏਜੰਟ ਸੰਭਾਲਦੇ ਹਨ (ਉਦਾਹਰਨ ਵਜੋਂ, ਬਜਟ ਏਜੰਟ, ਲੋਜਿਸਟਿਕਸ ਏਜੰਟ, ਮਾਰਕੀਟਿੰਗ ਏਜੰਟ).
  * **ਵਰਚੁਅਲ ਸਹਾਇਕ**: ਇੱਕ ਮੁੱਖ ਸਹਾਇਕ ਏਜੰਟ ਹੋਰ ਵਿਸ਼ੇਸ਼ ਏਜੰਟਾਂ ਨੂੰ ਸਮਾਂ-ਸਾਰਣੀ ਬਣਾਉਣ, ਖੋਜ ਕਰਨ ਅਤੇ ਬੁਕਿੰਗ ਵਰਗੇ ਕੰਮ ਸੌਂਪਦਾ ਹੈ।
  * **ਸਵੈਚਾਲਿਤ ਸਮੱਗਰੀ ਸਿਰਜਣਾ**: ਇੱਕ workflow ਜਿਸ ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਸਮੱਗਰੀ ਦਾ ਖਰੜਾ ਲਿਖਦਾ ਹੈ, ਦੂਜਾ ਉਸਦੀ ਸ਼ੁੱਧਤਾ ਅਤੇ ਲਹਿਜ਼ੇ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ ਤੀਜਾ ਇਸਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।

### ਮਲਟੀ-ਏਜੰਟ ਪੈਟਰਨ

ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਨੂੰ ਕਈ ਪੈਟਰਨਾਂ ਵਿੱਚ ਵਿਵਸਥਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਜੋ ਇਹ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ ਕਿ ਉਹ ਆਪਸ ਵਿੱਚ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ:

  * **ਕ੍ਰਮਵਾਰ**: ਏਜੰਟ ਪਹਿਲਾਂ ਤੋਂ ਨਿਰਧਾਰਤ ਕ੍ਰਮ ਵਿੱਚ ਕੰਮ ਕਰਦੇ ਹਨ, ਜਿਵੇਂ ਅਸੈਂਬਲੀ ਲਾਈਨ। ਇੱਕ ਏਜੰਟ ਦਾ ਆਉਟਪੁੱਟ ਅਗਲੇ ਏਜੰਟ ਦਾ ਇਨਪੁੱਟ ਬਣ ਜਾਂਦਾ ਹੈ।
  * **ਸਮਕਾਲੀ**: ਏਜੰਟ ਕਿਸੇ ਕੰਮ ਦੇ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਉੱਤੇ ਸਮਾਂਤਰ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਅੰਤ ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੇ ਨਤੀਜਿਆਂ ਨੂੰ ਇਕੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।
  * **ਕੰਡੀਸ਼ਨਲ**: ਏਜੰਟ ਦੇ ਆਉਟਪੁੱਟ ਦੇ ਆਧਾਰ 'ਤੇ workflow ਵੱਖ-ਵੱਖ ਰਸਤੇ ਅਪਣਾਉਂਦਾ ਹੈ, ਬਿਲਕੁਲ if-then-else ਸਟੇਟਮੈਂਟ ਵਾਂਗ।

## 2\. Microsoft Agent Framework Workflow ਆਰਕੀਟੈਕਚਰ

Agent Framework ਦਾ workflow ਸਿਸਟਮ ਇੱਕ ਉੱਨਤ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਇੰਜਣ ਹੈ, ਜੋ ਕਈ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਗੁੰਝਲਦਾਰ ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਸੰਭਾਲਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਇਹ ਗ੍ਰਾਫ-ਅਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ ਉੱਤੇ ਬਣਿਆ ਹੈ, ਜੋ [Pregel-ਸ਼ੈਲੀ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਮਾਡਲ](https://kowshik.github.io/JPregel/pregel_paper.pdf)ਵਰਤਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਪ੍ਰੋਸੈਸਿੰਗ ਸਮਕਾਲੀ ਕਦਮਾਂ ਵਿੱਚ ਹੁੰਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ “supersteps” ਕਿਹਾ ਜਾਂਦਾ ਹੈ।

### ਮੁੱਖ ਕੰਪੋਨੈਂਟ

ਇਸ ਆਰਕੀਟੈਕਚਰ ਦੇ ਤਿੰਨ ਮੁੱਖ ਹਿੱਸੇ ਹਨ:

1.  **ਐਗਜ਼ਿਕਿਊਟਰ**: ਇਹ ਬੁਨਿਆਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਇਕਾਈਆਂ ਹਨ। ਸਾਡੀਆਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ, ਇੱਕ `Agent` ਐਗਜ਼ਿਕਿਊਟਰ ਦੀ ਇੱਕ ਕਿਸਮ ਹੈ। ਹਰ ਐਗਜ਼ਿਕਿਊਟਰ ਵਿੱਚ ਕਈ message handler ਹੋ ਸਕਦੇ ਹਨ, ਜੋ ਮਿਲੇ ਸੁਨੇਹੇ ਦੀ ਕਿਸਮ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਆਪ ਚਾਲੂ ਹੋ ਜਾਂਦੇ ਹਨ।
2.  **ਐੱਜ**: ਇਹ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ ਕਿ ਸੁਨੇਹੇ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਵਿਚਕਾਰ ਕਿਹੜਾ ਰਸਤਾ ਲੈਂਦੇ ਹਨ। ਐੱਜਾਂ ਉੱਤੇ ਸ਼ਰਤਾਂ ਲਗਾਈਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ workflow ਗ੍ਰਾਫ ਵਿੱਚ ਜਾਣਕਾਰੀ ਨੂੰ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਰੂਟ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।
3.  **Workflow**: ਇਹ ਕੰਪੋਨੈਂਟ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਦਾ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ ਅਤੇ ਐਗਜ਼ਿਕਿਊਟਰਾਂ, ਐੱਜਾਂ ਅਤੇ ਸਮੁੱਚੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰਵਾਹ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਸੁਨੇਹਿਆਂ ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਸਹੀ ਕ੍ਰਮ ਵਿੱਚ ਹੋਵੇ ਅਤੇ ਨਿਗਰਾਨੀ ਲਈ ਇਵੈਂਟ ਸਟ੍ਰੀਮ ਕੀਤੇ ਜਾਣ।

*workflow ਸਿਸਟਮ ਦੇ ਮੁੱਖ ਕੰਪੋਨੈਂਟਾਂ ਨੂੰ ਦਰਸਾਉਂਦਾ ਚਿੱਤਰ.*

ਇਹ ਬਣਤਰ ਕ੍ਰਮਵਾਰ ਚੇਨਾਂ, ਫੈਨ-ਆਉਟ/ਸਮਾਂਤਰ ਪ੍ਰੋਸੈਸਿੰਗ ਲਈ ਫੈਨ-ਇਨ ਅਤੇ ਕੰਡੀਸ਼ਨਲ ਪ੍ਰਵਾਹਾਂ ਲਈ switch-case ਤਰਕ ਵਰਗੇ ਬੁਨਿਆਦੀ ਪੈਟਰਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਜ਼ਬੂਤ ਅਤੇ ਸਕੇਲੇਬਲ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੀ ਹੈ।

## 3\. ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਅਤੇ ਕੋਡ ਵਿਸ਼ਲੇਸ਼ਣ

ਹੁਣ ਆਓ ਵੇਖੀਏ ਕਿ ਫਰੇਮਵਰਕ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵੱਖ-ਵੱਖ workflow ਪੈਟਰਨ ਕਿਵੇਂ ਲਾਗੂ ਕਰਨੇ ਹਨ। ਹਰ ਉਦਾਹਰਨ ਲਈ ਅਸੀਂ Python ਅਤੇ .NET ਦੋਵਾਂ ਦਾ ਕੋਡ ਵੇਖਾਂਗੇ।

### ਕੇਸ 1: ਬੁਨਿਆਦੀ ਕ੍ਰਮਵਾਰ Workflow

ਇਹ ਸਭ ਤੋਂ ਸੌਖਾ ਪੈਟਰਨ ਹੈ, ਜਿਸ ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਦਾ ਆਉਟਪੁੱਟ ਸਿੱਧਾ ਦੂਜੇ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਸਾਡੇ ਦ੍ਰਿਸ਼ ਵਿੱਚ ਇੱਕ ਹੋਟਲ ਦਾ `FrontDesk` ਏਜੰਟ ਯਾਤਰਾ ਬਾਰੇ ਸਿਫ਼ਾਰਸ਼ ਦਿੰਦਾ ਹੈ, ਜਿਸਦੀ ਬਾਅਦ ਵਿੱਚ ਸਮੀਖਿਆ ਇੱਕ `Concierge` ਏਜੰਟ ਕਰਦਾ ਹੈ।

*ਬੁਨਿਆਦੀ FrontDesk -\> Concierge workflow ਦਾ ਚਿੱਤਰ.*

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯਾਤਰੀ ਪੈਰਿਸ ਵਿੱਚ ਘੁੰਮਣ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਮੰਗਦਾ ਹੈ।

1.  The `FrontDesk` ਏਜੰਟ, ਜਿਸਨੂੰ ਸੰਖੇਪ ਜਵਾਬ ਦੇਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ, Louvre Museum ਜਾਣ ਦਾ ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ।
2.  The `Concierge` ਏਜੰਟ, ਜੋ ਅਸਲੀ ਤਜਰਬਿਆਂ ਨੂੰ ਤਰਜੀਹ ਦਿੰਦਾ ਹੈ, ਇਹ ਸੁਝਾਅ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। ਉਹ ਸਿਫ਼ਾਰਸ਼ ਦੀ ਸਮੀਖਿਆ ਕਰਕੇ ਹੋਰ ਸਥਾਨਕ ਅਤੇ ਘੱਟ ਸੈਲਾਨੀ-ਕੇਂਦ੍ਰਿਤ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ।

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

Python ਉਦਾਹਰਨ ਵਿੱਚ, ਅਸੀਂ ਪਹਿਲਾਂ ਦੋਵੇਂ ਏਜੰਟਾਂ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਕੇ ਬਣਾਉਂਦੇ ਹਾਂ ਅਤੇ ਹਰ ਇੱਕ ਲਈ ਖਾਸ ਹਦਾਇਤਾਂ ਦਿੰਦੇ ਹਾਂ।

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

ਅੱਗੇ, `WorkflowBuilder` ਗ੍ਰਾਫ ਬਣਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। `front_desk_agent` workflow ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਆਪਣਾ ਜਵਾਬ `reviewer_agent`ਨੂੰ ਭੇਜਦਾ ਹੈ। ਸਮੀਖਿਆਕਾਰ ਦਾ ਜਵਾਬ workflow ਦਾ ਆਉਟਪੁੱਟ ਹੁੰਦਾ ਹੈ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

ਅੰਤ ਵਿੱਚ, ਸ਼ੁਰੂਆਤੀ ਯੂਜ਼ਰ ਪ੍ਰੌਮਪਟ ਨਾਲ workflow ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਲਾਗੂਕਰਨ ਵੀ ਲਗਭਗ ਇਸੇ ਤਰਕ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ। ਪਹਿਲਾਂ ਏਜੰਟਾਂ ਦੇ ਨਾਂ ਅਤੇ ਹਦਾਇਤਾਂ ਲਈ ਸਥਿਰ ਮੁੱਲ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ਏਜੰਟ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਤੋਂ ਮਿਲੇ ਮਾਡਲ-ਅਧਾਰਿਤ Responses ਕਲਾਇੰਟ ਨੂੰ ਸਾਂਝਾ ਵਰਤਦੇ ਹਨ। `WorkflowBuilder` ਸਮੀਖਿਆਕਾਰ ਵੱਲ ਫਰੰਟ ਡੈਸਕ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਭੇਜਦਾ ਹੈ।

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

ਫਿਰ ਯੂਜ਼ਰ ਦੇ ਸੁਨੇਹੇ ਨਾਲ workflow ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜੇ ਸਟ੍ਰੀਮ ਰਾਹੀਂ ਵਾਪਸ ਭੇਜੇ ਜਾਂਦੇ ਹਨ।

### ਕੇਸ 2: ਕਈ-ਪੜਾਅ ਵਾਲਾ ਕ੍ਰਮਵਾਰ Workflow

ਇਹ ਪੈਟਰਨ ਬੁਨਿਆਦੀ ਕ੍ਰਮ ਵਿੱਚ ਹੋਰ ਏਜੰਟ ਜੋੜਦਾ ਹੈ। ਇਹ ਉਨ੍ਹਾਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਲਈ ਆਦਰਸ਼ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸੁਧਾਰ ਜਾਂ ਤਬਦੀਲੀ ਦੇ ਕਈ ਪੜਾਅ ਲੋੜੀਂਦੇ ਹਨ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯੂਜ਼ਰ ਲਿਵਿੰਗ ਰੂਮ ਦੇ ਵਰਣਨ ਜਾਂ ਚਿੱਤਰ ਦੇ ਆਧਾਰ 'ਤੇ ਫਰਨੀਚਰ ਦੀ ਕੀਮਤ ਦਾ ਅੰਦਾਜ਼ਾ ਮੰਗਦਾ ਹੈ।

1.  **Sales-Agent**: ਫਰਨੀਚਰ ਦੀਆਂ ਚੀਜ਼ਾਂ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ ਅਤੇ ਇੱਕ ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ।
2.  **Price-Agent**: ਚੀਜ਼ਾਂ ਦੀ ਸੂਚੀ ਲੈ ਕੇ ਵਿਸਤ੍ਰਿਤ ਕੀਮਤ-ਵੰਡ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਘੱਟ ਬਜਟ, ਦਰਮਿਆਨੇ ਅਤੇ ਪ੍ਰੀਮੀਅਮ ਵਿਕਲਪ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ।
3.  **Quote-Agent**: ਕੀਮਤਾਂ ਵਾਲੀ ਸੂਚੀ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ Markdown ਵਿੱਚ ਰਸਮੀ ਕੋਟ ਦਸਤਾਵੇਜ਼ ਦੇ ਰੂਪ ਵਿੱਚ ਤਿਆਰ ਕਰਦਾ ਹੈ।

*Sales -\> Price -\> Quote workflow ਦਾ ਚਿੱਤਰ.*

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਤਿੰਨ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਹਰ ਇੱਕ ਦੀ ਵਿਸ਼ੇਸ਼ ਭੂਮਿਕਾ ਹੁੰਦੀ ਹੈ। ਚੇਨ ਬਣਾਉਣ ਲਈ workflow ਵਿੱਚ `add_edge` ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ਇਨਪੁੱਟ ਕਮਰੇ ਦਾ ਲਿਖਤੀ ਵਰਣਨ ਹੁੰਦਾ ਹੈ। ਹਰ ਏਜੰਟ ਆਪਣਾ ਜਵਾਬ ਅਗਲੇ ਏਜੰਟ ਨੂੰ ਦਿੰਦਾ ਹੈ। Quote-Agent ਦਾ ਜਵਾਬ workflow ਦਾ ਆਉਟਪੁੱਟ ਹੁੰਦਾ ਹੈ।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਉਦਾਹਰਨ Python ਵਾਲੇ ਸੰਸਕਰਣ ਵਰਗੀ ਹੈ। ਤਿੰਨ ਏਜੰਟ (`salesAgent`, `priceAgent`, `quoteAgent`) ਬਣਾਏ ਜਾਂਦੇ ਹਨ। `WorkflowBuilder` ਉਨ੍ਹਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਜੋੜਦਾ ਹੈ।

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

ਯੂਜ਼ਰ ਦਾ ਸੁਨੇਹਾ ਚਿੱਤਰ ਦੇ ਡੇਟਾ (ਨੂੰ ਬਾਈਟਾਂ ਵਜੋਂ) ਅਤੇ ਲਿਖਤੀ ਪ੍ਰੌਮਪਟ ਸਮੇਤ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ। `InProcessExecution.RunStreamingAsync` ਵਿਧੀ workflow ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ ਅਤੇ ਅੰਤਿਮ ਆਉਟਪੁੱਟ ਸਟ੍ਰੀਮ ਤੋਂ ਲਿਆ ਜਾਂਦਾ ਹੈ।

### ਕੇਸ 3: ਸਮਕਾਲੀ Workflow

ਇਹ ਪੈਟਰਨ ਉਦੋਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਸਮਾਂ ਬਚਾਉਣ ਲਈ ਕੰਮ ਇੱਕੋ ਸਮੇਂ ਕੀਤੇ ਜਾ ਸਕਣ। ਇਸ ਵਿੱਚ ਕਈ ਏਜੰਟਾਂ ਵੱਲ “ਫੈਨ-ਆਉਟ” ਅਤੇ ਨਤੀਜੇ ਇਕੱਠੇ ਕਰਨ ਲਈ “ਫੈਨ-ਇਨ” ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇੱਕ ਯੂਜ਼ਰ Seattle ਦੀ ਯਾਤਰਾ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਲਈ ਕਹਿੰਦਾ ਹੈ।

1.  **Dispatcher (ਫੈਨ-ਆਉਟ)**: ਯੂਜ਼ਰ ਦੀ ਬੇਨਤੀ ਇੱਕੋ ਸਮੇਂ ਦੋ ਏਜੰਟਾਂ ਨੂੰ ਭੇਜੀ ਜਾਂਦੀ ਹੈ।
2.  **Researcher-Agent**: ਦਸੰਬਰ ਵਿੱਚ Seattle ਦੀ ਯਾਤਰਾ ਲਈ ਆਕਰਸ਼ਣਾਂ, ਮੌਸਮ ਅਤੇ ਮਹੱਤਵਪੂਰਨ ਗੱਲਾਂ ਬਾਰੇ ਖੋਜ ਕਰਦਾ ਹੈ।
3.  **Plan-Agent**: ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਦਿਨ-ਦਰ-ਦਿਨ ਦੀ ਵਿਸਤ੍ਰਿਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਹੈ।
4.  **Aggregator (ਫੈਨ-ਇਨ)**: ਖੋਜਕਾਰ ਅਤੇ ਯੋਜਨਾਕਾਰ ਦੋਵਾਂ ਦੇ ਆਉਟਪੁੱਟ ਇਕੱਠੇ ਕਰਕੇ ਅੰਤਿਮ ਨਤੀਜੇ ਵਜੋਂ ਪੇਸ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

*ਸਮਕਾਲੀ Researcher ਅਤੇ Planner workflow ਦਾ ਚਿੱਤਰ.*

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਨੋਟਬੁੱਕ ਇੱਕ `InputDispatcher` ਐਗਜ਼ਿਕਿਊਟਰ ਵਰਤਦੀ ਹੈ, ਜੋ ਇੱਕੋ ਬੇਨਤੀ ਦੋਵੇਂ ਏਜੰਟਾਂ ਨੂੰ ਭੇਜਦਾ ਹੈ। `WorkflowBuilder` ਫਿਰ ਉਸ ਸੁਨੇਹੇ ਨੂੰ ਫੈਨ-ਆਉਟ ਕਰਦਾ ਹੈ ਅਤੇ ਦੋਵੇਂ ਏਜੰਟਾਂ ਨੂੰ ਆਉਟਪੁੱਟ ਐਗਜ਼ਿਕਿਊਟਰ ਵਜੋਂ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ:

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

ਦੋਵੇਂ ਏਜੰਟ ਮੂਲ ਬੇਨਤੀ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ। ਯੋਜਨਾਕਾਰ ਉਸ ਬੇਨਤੀ ਤੋਂ ਯਾਤਰਾ-ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਹੈ; ਇਸ ਗ੍ਰਾਫ ਵਿੱਚ ਉਹ ਖੋਜਕਾਰ ਦਾ ਜਵਾਬ ਨਹੀਂ ਵਰਤ ਸਕਦਾ। ਹਰ ਜਵਾਬ ਨੂੰ ਉਸਦੇ `event.executor_id`ਨਾਲ ਲੇਬਲ ਕਰਨ ਲਈ workflow ਦੇ ਆਉਟਪੁੱਟ ਇਵੈਂਟ ਸਟ੍ਰੀਮ ਕਰੋ; ਪੂਰਾ ਹੋਣ ਦਾ ਕ੍ਰਮ ਬਦਲ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਜਵਾਬ ਦੀ ਸਥਿਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਅਰਥ ਨਾ ਕੱਢੋ।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ਜੇ ਯੋਜਨਾਕਾਰ ਨੂੰ ਖੋਜਕਾਰ ਦੇ ਨਤੀਜੇ ਵਰਤਣੇ ਹੋਣ, ਤਾਂ ਫੈਨ-ਆਉਟ ਦੀ ਬਜਾਏ ਕ੍ਰਮਵਾਰ ਐੱਜ ਵਰਤੋ:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ਕ੍ਰਮਵਾਰ ਗ੍ਰਾਫ ਯੋਜਨਾਕਾਰ ਦੇ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਖੋਜਕਾਰ ਦਾ ਆਉਟਪੁੱਟ ਉਸਨੂੰ ਭੇਜਦਾ ਹੈ। ਇਸ ਪੈਟਰਨ ਲਈ [ਕ੍ਰਮਵਾਰ workflow ਦੀ ਉਦਾਹਰਨ](#case-2-multi-step-sequential-workflow) ਵੇਖੋ।

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਵਿੱਚ ਇਸ ਪੈਟਰਨ ਲਈ ਹੋਰ ਸਪਸ਼ਟ ਪਰਿਭਾਸ਼ਾ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਕਸਟਮ ਐਗਜ਼ਿਕਿਊਟਰ (`ConcurrentStartExecutor` ਅਤੇ `ConcurrentAggregationExecutor`) ਫੈਨ-ਆਉਟ ਅਤੇ ਫੈਨ-ਇਨ ਤਰਕ ਸੰਭਾਲਣ ਲਈ ਬਣਾਏ ਜਾਂਦੇ ਹਨ।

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

ਫਿਰ `WorkflowBuilder` ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ `AddFanOutEdge` ਅਤੇ `AddFanInBarrierEdge` ਕਸਟਮ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਅਤੇ ਏਜੰਟਾਂ ਨਾਲ ਗ੍ਰਾਫ ਬਣਾਉਣ ਲਈ।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ਕੇਸ 4: ਕੰਡੀਸ਼ਨਲ Workflow

ਕੰਡੀਸ਼ਨਲ workflow ਬ੍ਰਾਂਚਿੰਗ ਤਰਕ ਜੋੜਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਸਿਸਟਮ ਵਿਚਕਾਰਲੇ ਨਤੀਜਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਵੱਖ-ਵੱਖ ਰਸਤੇ ਅਪਣਾ ਸਕਦਾ ਹੈ।

#### ਦ੍ਰਿਸ਼ ਦੀ ਪਿਛੋਕੜ

ਇਹ workflow ਤਕਨੀਕੀ ਟਿਊਟੋਰਿਅਲ ਬਣਾਉਣ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰਦਾ ਹੈ।

1.  **Evangelist-Agent**: ਦਿੱਤੀ ਰੂਪਰੇਖਾ ਅਤੇ URLs ਦੇ ਆਧਾਰ 'ਤੇ ਟਿਊਟੋਰਿਅਲ ਦਾ ਖਰੜਾ ਲਿਖਦਾ ਹੈ।
2.  **ContentReviewer-Agent**: ਖਰੜੇ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ। ਇਹ ਜਾਂਚਦਾ ਹੈ ਕਿ ਸ਼ਬਦ-ਗਿਣਤੀ 200 ਸ਼ਬਦਾਂ ਤੋਂ ਵੱਧ ਹੈ ਜਾਂ ਨਹੀਂ।
3.  **ਕੰਡੀਸ਼ਨਲ ਬ੍ਰਾਂਚ**:
      * **ਮਨਜ਼ੂਰ ਹੋਣ 'ਤੇ (`Yes`)**: workflow ਅੱਗੇ `Publisher-Agent`.
      * **ਰੱਦ ਹੋਣ 'ਤੇ (`No`)**: workflow ਰੁਕ ਜਾਂਦਾ ਹੈ ਅਤੇ ਰੱਦ ਕਰਨ ਦਾ ਕਾਰਨ ਆਉਟਪੁੱਟ ਕਰਦਾ ਹੈ।
4.  **Publisher-Agent**: ਜੇ ਖਰੜਾ ਮਨਜ਼ੂਰ ਹੋਵੇ, ਤਾਂ ਇਹ ਏਜੰਟ ਸਮੱਗਰੀ ਨੂੰ Markdown ਫ਼ਾਈਲ ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ।

#### Python ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਇਹ ਉਦਾਹਰਨ ਇੱਕ ਕਸਟਮ ਫੰਕਸ਼ਨ `select_targets`ਵਰਤਦੀ ਹੈ, ਤਾਂ ਜੋ ਕੰਡੀਸ਼ਨਲ ਤਰਕ ਲਾਗੂ ਕੀਤਾ ਜਾ ਸਕੇ। ਇਹ ਫੰਕਸ਼ਨ `add_multi_selection_edge_group` ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਮੀਖਿਆਕਾਰ ਦੇ ਆਉਟਪੁੱਟ ਵਿੱਚੋਂ `review_result` ਫੀਲਡ ਦੇ ਆਧਾਰ 'ਤੇ workflow ਨੂੰ ਦਿਸ਼ਾ ਦਿੰਦਾ ਹੈ।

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

ਕਸਟਮ ਐਗਜ਼ਿਕਿਊਟਰ, ਜਿਵੇਂ `to_reviewer_result` ਨੂੰ ਏਜੰਟਾਂ ਦੇ JSON ਆਉਟਪੁੱਟ ਨੂੰ ਪਾਰਸ ਕਰਕੇ ਮਜ਼ਬੂਤ ਕਿਸਮ ਵਾਲੇ ਆਬਜੈਕਟਾਂ ਵਿੱਚ ਬਦਲਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਦੀ ਚੋਣ ਫੰਕਸ਼ਨ ਜਾਂਚ ਕਰ ਸਕਦਾ ਹੈ।

#### .NET (C\#) ਲਾਗੂਕਰਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

.NET ਵਿੱਚ ਖਰੜਾ-ਲੇਖਕ ਪ੍ਰੋਜੈਕਟ ਦੇ Grounding with Bing Search ਕਨੈਕਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਸਮੀਖਿਆਕਾਰ ਦਾ structured response ਇੱਕ `ReviewResult`ਬਣ ਜਾਂਦਾ ਹੈ; ਟਾਈਪ ਕੀਤੀਆਂ ਐੱਜ ਸ਼ਰਤਾਂ Code Interpreter ਪਬਲਿਸ਼ਰ ਜਾਂ ਸੋਧ-ਸੂਚਨਾ ਦੀ ਚੋਣ ਕਰਦੀਆਂ ਹਨ।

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

ਸਿਰਫ਼ `Yes` ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ `publishExecutor`; `No` ਸੋਧ ਲਈ ਕਾਰਨ ਅਤੇ ਖਰੜਾ ਵਾਪਸ ਭੇਜਦਾ ਹੈ। ਸਮੀਖਿਆ ਐਗਜ਼ਿਕਿਊਟਰ ਕਿਸੇ ਹੋਰ ਮੁੱਲ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ।

## ਸਿੱਟਾ

Microsoft Agent Framework Workflow ਗੁੰਝਲਦਾਰ, ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਲਈ ਮਜ਼ਬੂਤ ਅਤੇ ਲਚਕੀਲਾ ਆਧਾਰ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਇਸਦੇ ਗ੍ਰਾਫ-ਅਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ ਅਤੇ ਮੁੱਖ ਕੰਪੋਨੈਂਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਡਿਵੈਲਪਰ Python ਅਤੇ .NET ਦੋਵਾਂ ਵਿੱਚ ਉੱਨਤ workflow ਡਿਜ਼ਾਈਨ ਅਤੇ ਲਾਗੂ ਕਰ ਸਕਦੇ ਹਨ। ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਸਧਾਰਣ ਕ੍ਰਮਵਾਰ ਪ੍ਰੋਸੈਸਿੰਗ, ਸਮਾਂਤਰ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਜਾਂ ਗਤੀਸ਼ੀਲ ਕੰਡੀਸ਼ਨਲ ਤਰਕ ਦੀ ਲੋੜ ਹੋਵੇ, ਫਰੇਮਵਰਕ ਸ਼ਕਤੀਸ਼ਾਲੀ, ਸਕੇਲੇਬਲ ਅਤੇ ਟਾਈਪ-ਸੁਰੱਖਿਅਤ AI-ਸੰਚਾਲਿਤ ਹੱਲ ਬਣਾਉਣ ਲਈ ਲੋੜੀਂਦੇ ਟੂਲ ਦਿੰਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->