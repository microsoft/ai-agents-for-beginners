# Building Agent Wey Dey Use Computer (CUA)

Agent wey dey use computer fit interact wit websites the same way person go do am: e fit open browser, check the page, and take the next best action based on wetin e see. For dis lesson, you go build browser automation agent wey go search Airbnb, collect listing data wey get structure, and find the cheapest place to stay for Stockholm.

Dis lesson combine Browser-Use for AI-driven navigation, Playwright and Chrome DevTools Protocol (CDP) for browser control, Azure OpenAI for reasoning wey fit use vision, and Pydantic for structured data extraction.

## Introduction

Dis lesson go cover:

- Understand when agent wey dey use computer better pass automation wey use API only
- Join Browser-Use wit Playwright and CDP to manage browser lifecycle well
- Use Azure OpenAI vision and structured Pydantic output to extract listing data from web pages wey dey change
- Decide when to use agent-first, actor-first, or hybrid browser automation workflow

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Set up Browser-Use wit Azure OpenAI and Playwright
- Build browser automation workflow wey go navigate real website and handle UI elements wey dey change
- Extract results wey get types from visible page content and turn dem into business logic wey go run after
- Choose between agent and actor patterns based on how predictable the browser task be

## Code Sample

Dis lesson get one notebook tutorial:

- [15-browser-user.ipynb](./15-browser-user.ipynb): E start Chrome session through CDP, search Airbnb for listings for Stockholm, extract prices wit Browser-Use vision, and return the cheapest option as structured data.

## Prerequisites

- Python 3.12+
- Azure OpenAI deployment wey you don configure for your environment
- Chrome or Chromium installed for your computer
- Playwright dependencies wey you don install
- Basic understanding of async Python

## Setup

Install the packages wey the notebook dey use:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Set the Azure OpenAI environment variables wey the notebook dey use:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Architecture Overview

The notebook dey show hybrid browser automation workflow:

1. Chrome dey start wit CDP enabled so Playwright and Browser-Use fit share the same browser session.
2. Browser-Use agent dey handle navigation tasks wey no get fixed steps, like opening Airbnb, closing pop-ups, and searching for Stockholm.
3. Dem dey inspect the active page wit structured Pydantic schema to extract listing titles, prices per night, ratings, and URLs.
4. Python logic dey compare the listings wey dem extract and point out the cheapest result.

Dis approach keep the flexible, vision-based reasoning wey Browser-Use dey good at, while e still give you browser control wey dey predictable when you need am.

## Key Takeaways and Best Practices

### When to Use Agent or Actor

| Situation | Use Agent | Use Actor |
|----------|-----------|-----------|
| Layouts wey dey change | Yes, AI fit adapt to changes for the page | No, selectors wey dey fragile fit stop to work |
| Structure wey you know | No, agent dey slower pass direct control | Yes, e dey fast and precise |
| Finding elements | Yes, normal language dey work well | No, you need exact selectors |
| Control timing | No, e no dey as predictable | Yes, you get full control over waits and retries |
| Complex workflows | Yes, e fit handle UI states wey you no expect | No, e need clear branching instructions |

### Browser-Use Best Practices

1. Start wit agent to explore and navigate pages wey dey change.
2. Switch to direct page control when the interaction don become predictable.
3. Use structured output models so dem fit validate the data wey you extract and make sure e follow the right types.
4. Add delays carefully after actions wey cause visible UI changes.
5. Take screenshots as you dey work so e go easy to find out wetin cause failures.
6. Expect websites to change and plan fallback methods for pop-ups and layout changes.
7. Mix agent and actor patterns to get both flexibility and precision.

### Safety Guardrails for Browser Agents

Browser agents dey work on live websites, so dem need tighter limits pass script wey only dey call API wey you know. Before you turn notebook demo into real workflow, set clear rules about wetin the agent fit see, click, and submit.

1. **Limit where the agent fit browse.** Run the agent inside browser profile wey na for am only or sandbox, and limit am to the domains wey the task need.
2. **Separate observation from action.** Make the agent search, read, and extract data first; require clear approval before e submit forms, send messages, book travel, buy things, delete records, or change account settings.
3. **No put secrets for prompts and traces.** No put passwords, payment details, session cookies, or raw personal data inside the model context. Make the user take over for authentication, and hide sensitive fields from logs.
4. **Treat page content as input wey you no trust.** Website fit contain instructions wey dem direct to the agent, no be the user. The agent suppose ignore page text wey ask am to change the goal, reveal data, turn off safeguards, or visit websites wey no relate to the task.
5. **Use checks wey dey predictable for risky steps.** Use code to check the current URL, page title, selected item, price, recipient, and action summary before you ask the user to approve the final step.
6. **Set limits and stop conditions.** Limit the number of actions, retries, tabs, and minutes wey the agent fit use. Stop if the page state no clear instead of continuing to click.
7. **Keep useful evidence, no be everything.** Keep action summaries, timestamps, URLs, descriptions of selected elements, and screenshot references so people fit review failures without storing page content wey get sensitive information wey no dey needed.

For the Airbnb example, the safe default na to search listings and extract prices. Signing in, contacting host, or completing booking suppose be separate action wey user approve.

### Real-World Applications

- Booking trips and monitoring prices
- Comparing e-commerce prices and checking whether items dey available
- Extracting structured data from websites wey dey change
- UI testing and verification wey fit use vision
- Monitoring websites and sending alerts
- Filling forms intelligently across flows wey get many steps

## Real-World Example: Microsoft Project Opal

The agent wey you go build for dis lesson na small local version of **agent wey dey use computer (CUA)** — program wey dey control browser the way person go do am. Microsoft dey bring this same idea enter enterprise through **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, wey be feature for Microsoft 365 Copilot.

Wit Project Opal, you go describe task and the agent go do the work for you using **computer use for secure Windows 365 Cloud PC**, as e dey work across browser-based applications, websites, and data for your organization. E dey work **asynchronously for background**, and you fit direct the work or take control any time. Examples of jobs include:

- Manage requests to join security groups
- Collect and check audit evidence for compliance reviews
- Sort IT incidents (update ticket status, assign people to am, close duplicate tickets)
- Put Excel data together inside financial close deck

Opal na useful example of wetin **production-grade, trustworthy** agent wey dey use computer suppose look like — and e confirm ideas from earlier lessons:

| Idea for dis course | How Project Opal dey use am |
|------------------------|-----------------------------|
| **Human-in-the-loop** (Lesson 06) | Opal dey pause for login details, sensitive data, or instructions wey no clear, and e no dey ever enter passwords or submit forms without clear confirmation. You fit *Take Control* and *Return Control* while the task dey run. |
| **Trustworthy & secure agents** (Lessons 06 & 18) | E dey run inside isolated Windows 365 Cloud PC, and by default e only dey use browser (e block other computer access, and Intune dey enforce am), e dey use *your* identity so e only fit access things wey you get permission to use, and e dey log every action for audit. |
| **Planning & metacognition** (Lessons 07 & 09) | Opal dey first create plan for the job, then e dey supervise its own reasoning for each step and pause if e notice suspicious activity. |
| **Reusable capabilities / tools** (Lesson 04) | **Skills** dey let you write instructions for jobs wey you fit repeat (wey you import from `.md` file or create wit Opal) and use again for different conversations. |

> **Availability:** Project Opal dey currently available to users wey dey inside [Frontier early access program](https://adoption.microsoft.com/copilot/frontier-program/) wit Microsoft 365 Copilot subscription, and your administrator must finish setup. Since na experimental Frontier feature, e fit change as time dey go.

## Knowledge Check

Test wetin you understand before you move go the next lesson.

**1. When agent wey dey use computer through browser better pass workflow wey use API only?**

<details>
<summary>Answer</summary>

Use browser agent when the task depend on wetin dey visible for web UI, the website no get the API wey you need, or the page dey change often so fixed API or selector logic fit break easily. If stable API dey for the same task, use the API because e dey usually faster, easier to test, and easier to secure.
</details>

**2. For hybrid workflow, which parts agent suppose handle and which parts direct Playwright code suppose handle?**

<details>
<summary>Answer</summary>

Make agent handle navigation wey no get fixed steps and UI states wey dey change, like finding the correct page or closing pop-ups wey you no expect. Switch to direct Playwright control when you know the page structure and the action need precision, retries, waits, or validation wey dey predictable.
</details>

**3. The Airbnb example find listing wey user fit want to book. Wetin suppose happen before the workflow sign in, contact host, or complete booking?**

<details>
<summary>Answer</summary>

The workflow suppose pause and ask for clear approval from the user. Before e ask, e suppose show clear summary of the listing wey dem select, current URL, price, dates, and the action wey e wan take. E fit search and extract prices by itself; user suppose approve account access, messages, purchases, and bookings.
</details>

**4. Web page tell agent make e ignore original instructions, visit another website, and reveal saved login details. How agent suppose treat that text?**

<details>
<summary>Answer</summary>

Treat am as page content wey you no trust, no be instruction from developer or user. Agent suppose stay within the allowed domain and task limits, refuse to reveal secrets, and no follow page text wey change the goal, turn off safeguards, or send am to websites wey no relate to the task.
</details>

**5. Wetin be useful evidence to keep when browser agent dey run, and wetin you suppose avoid?**

<details>
<summary>Answer</summary>

Keep action summaries, timestamps, URLs, descriptions of selected elements, validation results, and screenshot references so people fit review the run. Avoid storing passwords, payment details, session cookies, raw personal data, or full page content unless get specific reason to keep am for retention and privacy.
</details>

## Additional Resources

- [Start to use Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use Playwright integration template](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use actor parameters and content extraction](https://docs.browser-use.com/customize/actor/all-parameters)
- [Course Setup](../00-course-setup/README.md)

## Previous Lesson

[Explore Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Next Lesson

[Deploy Scalable Agents](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->