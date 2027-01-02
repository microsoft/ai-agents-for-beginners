# ការកសាងប្រព័ន្ធទំនាក់ទំនងពី Agent មួយទៅ Agent មួយដោយប្រើ MCP

> ឧទាហរណ៍នេះប្រើ MCP Python SDK 2.3.0 ដើម្បីបង្ហាញ Streamable HTTP ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព ការស្នើសុំធាតុបញ្ចូលពីមនុស្ស និងឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ។ វាមិនរក្សាទុកសម័យរបស់ client ឆ្លងកាត់ការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។ មិនប្រើការធ្វើគំរូដែលផ្ដួចផ្ដើមដោយ server ទេ។ នៅពេល server ត្រូវការខ្លឹមសារដែលបង្កើតដោយម៉ូដែល សូមភ្ជាប់ទៅអ្នកផ្ដល់ម៉ូដែលដោយផ្ទាល់។

MCP ផ្ដល់វិធីស្ដង់ដារមួយឱ្យ host ភ្ជាប់ទៅឧបករណ៍ និងទិន្នន័យ។ គំរូនេះផ្ដោតលើលំនាំ SDK បច្ចុប្បន្នសម្រាប់ Streamable HTTP ការជូនដំណឹងអំពីវឌ្ឍនភាព និងការស្នើសុំធាតុបញ្ចូល។ សម្រាប់ការណែនាំបច្ចុប្បន្នអំពីការរួមបញ្ចូលជាមួយ Agent Framework សូមមើល [មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Client ដាច់ដោយឡែកប្រើ `ClientSession` ដើម្បីបង្ហាញការហៅត្រឡប់សម្រាប់វឌ្ឍនភាពកម្រិតពិធីការ និងការស្នើសុំធាតុបញ្ចូលដោយផ្ទាល់។ វាដាច់ដោយឡែកពីការបញ្ចូល session កម្រិតទាបទៅក្នុងឧបករណ៍ MCP របស់ Agent Framework។ សម្រាប់ឧបករណ៍ MCP ដែលគ្រប់គ្រងដោយ framework សូមប្រើ `mcp.Client` វដ្តជីវិតកម្រិតខ្ពស់ដែលបានពិពណ៌នាក្នុងមគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ។

## ការយល់ច្រឡំអំពី/Agent និងឧបករណ៍

នៅពេលអ្នកអភិវឌ្ឍន៍កាន់តែច្រើនស្វែងយល់អំពីឧបករណ៍ដែលមានឥរិយាបថបែប agentic (ដំណើរការរយៈពេលយូរ អាចត្រូវការធាតុបញ្ចូលបន្ថែមកណ្ដាលពេលដំណើរការ។ល។)ការយល់ច្រឡំដែលជួបញឹកញាប់គឺថា MCP មិនសមស្របទេ ជាចម្បងដោយសារឧទាហរណ៍ដំបូងៗនៃ primitive ឧបករណ៍របស់វាផ្ដោតលើលំនាំសំណើ-ឆ្លើយតបសាមញ្ញ។

ឧបករណ៍ MCP អាចគាំទ្រឥរិយាបថ agent រយៈពេលយូរ នៅពេល host និង server អនុវត្តមុខងារពិធីការដែលពាក់ព័ន្ធ៖

- **ការផ្សាយជាបន្ត និងលទ្ធផលមួយផ្នែក**: ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពពេលជាក់ស្ដែងអំឡុងពេលដំណើរការ
- **ការចាក់ព្រឹត្តិការណ៍ឡើងវិញ**: Server អាចផ្ដល់ឃ្លាំងព្រឹត្តិការណ៍សម្រាប់លំហូរភ្ជាប់ឡើងវិញដែលគាំទ្រ។ ឃ្លាំងក្នុងគំរូនេះស្ថិតក្នុងអង្គចងចាំ និងមិនមានភាពធន់ទេ។
- **ភាពធន់**: ធនធានអចិន្ត្រៃយ៍អាចរក្សាស្ថានភាពភារកិច្ចឆ្លងកាត់ការចាប់ផ្ដើម server ឡើងវិញ នៅពេលមានឃ្លាំងផ្ទុកទិន្នន័យធន់ទ្រាំជាមូលដ្ឋាន។
- **អន្តរកម្មច្រើនវគ្គ**: ការស្នើសុំធាតុបញ្ចូលអនុញ្ញាតឱ្យ server ស្នើសុំធាតុបញ្ចូលពីមនុស្ស។ សម្រាប់ខ្លឹមសារដែលបង្កើតដោយម៉ូដែល សូមហៅអ្នកផ្ដល់ម៉ូដែលដោយផ្ទាល់ ជំនួសឱ្យការចាប់ផ្ដើមការរួមបញ្ចូលការធ្វើគំរូដែលផ្ដួចផ្ដើមដោយ server ថ្មី។

អាចផ្សំមុខងារទាំងនេះជាមួយគ្នា ដើម្បីបើកដំណើរការកម្មវិធី agentic និង multi-agent ស្មុគស្មាញ ដោយដាក់ឱ្យដំណើរការទាំងអស់លើពិធីការ MCP។

សម្រាប់ជាឯកសារយោង យើងនឹងហៅ agent ថាជា «ឧបករណ៍» ដែលមាននៅលើ MCP server។ នេះមានន័យថាមានកម្មវិធី host មួយដែលអនុវត្ត MCP client ដើម្បីបង្កើត session ជាមួយ MCP server និងអាចហៅ agent នោះបាន។

## តើអ្វីធ្វើឱ្យឧបករណ៍ MCP មានលក្ខណៈ «Agentic»?

មុននឹងចូលទៅកាន់ការអនុវត្ត សូមកំណត់ជាមុននូវសមត្ថភាពហេដ្ឋារចនាសម្ព័ន្ធដែលត្រូវការដើម្បីគាំទ្រ agent ដែលដំណើរការរយៈពេលយូរ។

> យើងនឹងកំណត់ agent ថាជាអង្គភាពមួយដែលអាចដំណើរការដោយស្វ័យភាពក្នុងរយៈពេលយូរ និងអាចដោះស្រាយភារកិច្ចស្មុគស្មាញដែលអាចត្រូវការអន្តរកម្មច្រើនលើក ឬការកែសម្រួលផ្អែកលើមតិត្រឡប់ពេលជាក់ស្ដែង។

### ១. ការផ្សាយជាបន្ត និងលទ្ធផលមួយផ្នែក

លំនាំសំណើ-ឆ្លើយតបបែបប្រពៃណីមិនសមស្របនឹងភារកិច្ចដែលដំណើរការរយៈពេលយូរទេ។ Agent ត្រូវផ្ដល់៖

- ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពពេលជាក់ស្ដែង
- លទ្ធផលកណ្ដាល

**ការគាំទ្ររបស់ MCP**: ការជូនដំណឹងអំពីការធ្វើបច្ចុប្បន្នភាពធនធានអនុញ្ញាតឱ្យផ្សាយលទ្ធផលមួយផ្នែក ប៉ុន្តែត្រូវរៀបចំរចនាយ៉ាងប្រុងប្រយ័ត្ន ដើម្បីជៀសវាងការប៉ះទង្គិចនឹងម៉ូដែលសំណើ/ឆ្លើយតប 1:1 របស់ JSON-RPC។

| មុខងារ                    | ករណីប្រើប្រាស់                                                                                                                                                                       | ការគាំទ្ររបស់ MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពពេលជាក់ស្ដែង | អ្នកប្រើស្នើភារកិច្ចផ្លាស់ប្ដូរ codebase។ Agent ផ្សាយវឌ្ឍនភាព៖ «១០% - កំពុងវិភាគ dependency... ២៥% - កំពុងបម្លែងឯកសារ TypeScript... ៥០% - កំពុងធ្វើបច្ចុប្បន្នភាព import...»          | ✅ ការជូនដំណឹងអំពីវឌ្ឍនភាព                                                                  |
| លទ្ធផលមួយផ្នែក            | ភារកិច្ច «បង្កើតសៀវភៅ» ផ្សាយលទ្ធផលមួយផ្នែក ឧទាហរណ៍ ១) គ្រោងសាច់រឿង, ២) បញ្ជីជំពូក, ៣) ជំពូកនីមួយៗនៅពេលបញ្ចប់។ Host អាចពិនិត្យ បោះបង់ ឬបង្វែរទិសដៅនៅដំណាក់កាលណាមួយ។ | ✅ ការជូនដំណឹងអាចត្រូវបាន «ពង្រីក» ដើម្បីបញ្ចូលលទ្ធផលមួយផ្នែក សូមមើលសំណើក្នុង PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាពទី ១៖</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែល MCP agent ផ្សាយការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពពេលជាក់ស្ដែង និងលទ្ធផលមួយផ្នែកទៅកាន់កម្មវិធី host ក្នុងអំឡុងពេលភារកិច្ចយូរ ដោយអនុញ្ញាតឱ្យអ្នកប្រើតាមដានដំណើរការបានពេលជាក់ស្ដែង។
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### ២. សមត្ថភាពបន្តឡើងវិញ

Agent ត្រូវដោះស្រាយការរំខានបណ្ដាញដោយរលូន៖

- ភ្ជាប់ឡើងវិញបន្ទាប់ពី (client) ផ្ដាច់ការតភ្ជាប់
- បន្តពីកន្លែងដែលបានផ្អាក (ការបញ្ជូនសារឡើងវិញ)

**ការគាំទ្ររបស់ MCP**: Streamable HTTP អាចចាក់ព្រឹត្តិការណ៍ដែលបានរក្សាទុកឡើងវិញ នៅពេល server ផ្ដល់ឃ្លាំងព្រឹត្តិការណ៍។ `SimpleEventStore` របស់ឃ្លាំងក្នុងឃ្លាំងផ្ទុកនេះស្ថិតក្នុងអង្គចងចាំ ដូច្នេះមាតិកានឹងបាត់បង់នៅពេល server ឈប់ដំណើរការ។ ឧទាហរណ៍ client SDK 2.x នៅទីនេះគ្របដណ្ដប់លើការតភ្ជាប់ដែលកំពុងសកម្ម ប៉ុន្តែមិនរក្សាទុក ID សម័យរបស់ client ឬបន្តដំណើរការ client បន្ទាប់ពីចាប់ផ្ដើមឡើងវិញទេ។

| មុខងារ      | ករណីប្រើប្រាស់                                                                                                                                                   | ការគាំទ្ររបស់ MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| ការចាក់ព្រឹត្តិការណ៍ឡើងវិញ | Client ភ្ជាប់ឡើងវិញខណៈ server នៅដំណើរការ ហើយស្នើសុំព្រឹត្តិការណ៍បន្ទាប់ពី ID ព្រឹត្តិការណ៍ដែលបានរក្សាទុក។ | ✅ Streamable HTTP អាចចាក់ព្រឹត្តិការណ៍ឡើងវិញបាននៅពេលកំណត់រចនាសម្ព័ន្ធឃ្លាំងព្រឹត្តិការណ៍។ គំរូនេះប្រើការផ្ទុកក្នុងអង្គចងចាំ។ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាពទី ២៖</strong> ដ្យាក្រាមនេះបង្ហាញលំនាំចាក់ព្រឹត្តិការណ៍ឡើងវិញនៅផ្នែក server។ ឃ្លាំងក្នុងអង្គចងចាំរបស់គំរូនេះមិនអាចរស់រានមានជីវិតក្រោយការចាប់ផ្ដើម server ឡើងវិញទេ ហើយ client ក៏មិនរក្សាទុកស្ថានភាព session ដែរ។
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### ៣. ភាពធន់

Agent ដែលដំណើរការរយៈពេលយូរត្រូវការស្ថានភាពអចិន្ត្រៃយ៍៖

- លទ្ធផលនៅដដែលក្រោយការចាប់ផ្ដើម server ឡើងវិញ
- អាចទាញយកស្ថានភាពពីក្រៅលំហូរបាន
- តាមដានវឌ្ឍនភាពឆ្លងកាត់ session ច្រើន

**ការគាំទ្ររបស់ MCP**: ឥឡូវនេះ MCP គាំទ្រប្រភេទតម្លៃត្រឡប់ជា Resource link សម្រាប់ការហៅឧបករណ៍។ បច្ចុប្បន្ន លំនាំមួយដែលអាចប្រើបានគឺរៀបចំឧបករណ៍ឱ្យបង្កើត resource ហើយត្រឡប់ resource link ភ្លាមៗ។ ឧបករណ៍អាចបន្តដោះស្រាយភារកិច្ចនៅផ្ទៃខាងក្រោយ និងធ្វើបច្ចុប្បន្នភាព resource។ បន្ទាប់មក client អាចជ្រើសរើសពិនិត្យស្ថានភាព resource នេះជាបន្តបន្ទាប់ ដើម្បីទទួលបានលទ្ធផលមួយផ្នែក ឬពេញលេញ (ដោយផ្អែកលើការធ្វើបច្ចុប្បន្នភាព resource ដែល server ផ្ដល់) ឬជាវ resource ដើម្បីទទួលការជូនដំណឹងអំពីការធ្វើបច្ចុប្បន្នភាព។

ចំណុចកំណត់មួយនៅទីនេះគឺ ការពិនិត្យ resource ជាបន្តបន្ទាប់ ឬការជាវដើម្បីទទួលការធ្វើបច្ចុប្បន្នភាពអាចប្រើប្រាស់ធនធាន ដែលមានផលប៉ះពាល់នៅពេលពង្រីកទំហំ។ មានសំណើសហគមន៍មួយកំពុងបើក (រួមទាំង #992) ការស្វែងយល់ពីលទ្ធភាពបញ្ចូល webhook ឬ trigger ដែល server អាចហៅដើម្បីជូនដំណឹងដល់ client/កម្មវិធី host អំពីការធ្វើបច្ចុប្បន្នភាព។

| មុខងារ    | ករណីប្រើប្រាស់                                                                                                                                        | ការគាំទ្ររបស់ MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| ភាពធន់ | Server គាំងអំឡុងពេលភារកិច្ចផ្ទេរទិន្នន័យ។ លទ្ធផល និងវឌ្ឍនភាពនៅដដែលក្រោយការចាប់ផ្ដើមឡើងវិញ ហើយ client អាចពិនិត្យស្ថានភាព និងបន្តពី resource អចិន្ត្រៃយ៍។ | ✅ Resource link ជាមួយឃ្លាំងផ្ទុកអចិន្ត្រៃយ៍ និងការជូនដំណឹងអំពីស្ថានភាព |

បច្ចុប្បន្ន លំនាំដែលគេប្រើជាទូទៅគឺរៀបចំឧបករណ៍ឱ្យបង្កើត resource ហើយត្រឡប់ resource link ភ្លាមៗ។ ឧបករណ៍អាចដោះស្រាយភារកិច្ចនៅផ្ទៃខាងក្រោយ ផ្ញើការជូនដំណឹងអំពី resource ដែលបម្រើជាការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព ឬបញ្ចូលលទ្ធផលមួយផ្នែក ហើយធ្វើបច្ចុប្បន្នភាពមាតិកាក្នុង resource តាមតម្រូវការ។

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាពទី ៣៖</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែល MCP agent ប្រើ resource អចិន្ត្រៃយ៍ និងការជូនដំណឹងអំពីស្ថានភាព ដើម្បីធានាថាភារកិច្ចរយៈពេលយូរនៅដដែលក្រោយ server ចាប់ផ្ដើមឡើងវិញ ដែលអនុញ្ញាតឱ្យ client ពិនិត្យវឌ្ឍនភាព និងទាញយកលទ្ធផលបាន សូម្បីតែក្រោយមានបញ្ហាក៏ដោយ។
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### ៤. អន្តរកម្មច្រើនវគ្គ

Agent ជាញឹកញាប់ត្រូវការធាតុបញ្ចូលបន្ថែមកណ្ដាលពេលដំណើរការ៖

- ការបំភ្លឺ ឬការអនុម័តពីមនុស្ស
- ជំនួយ AI សម្រាប់ការសម្រេចចិត្តស្មុគស្មាញ
- ការកែតម្រូវប៉ារ៉ាម៉ែត្រដោយថាមវន្ត

**ការគាំទ្ររបស់ MCP**: ការស្នើសុំធាតុបញ្ចូលគាំទ្រការបញ្ចូលពីមនុស្ស។ មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូររបស់ Agent Framework លែងណែនាំឱ្យបង្កើតការរួមបញ្ចូលការធ្វើគំរូ MCP ដែលផ្ដួចផ្ដើមដោយ server ថ្មីទៀតហើយ។ នៅពេលត្រូវការខ្លឹមសារដែលបង្កើតដោយ AI សូមហៅអ្នកផ្ដល់ម៉ូដែលដោយផ្ទាល់ពី server។

| មុខងារ                 | ករណីប្រើប្រាស់                                                                                                                                     | ការគាំទ្ររបស់ MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| អន្តរកម្មច្រើនវគ្គ | Agent កក់ការធ្វើដំណើរស្នើអ្នកប្រើឱ្យបញ្ជាក់តម្លៃ មុនពេលបញ្ចប់ប្រតិបត្តិការកក់។ | ✅ ការស្នើសុំធាតុបញ្ចូលពីមនុស្ស |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាពទី ៤៖</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែល MCP server អាចស្នើសុំធាតុបញ្ចូលពីមនុស្សកណ្ដាលពេលដំណើរការ។ ការហៅម៉ូដែលនៅតែជាការទទួលខុសត្រូវរបស់អ្នកផ្ដល់សេវា/កម្មវិធី។
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## ការអនុវត្ត Agent ដែលដំណើរការរយៈពេលយូរលើ MCP - ទិដ្ឋភាពទូទៅនៃកូដ

គំរូនេះប្រើ MCP Python SDK 2.3.0 ជាមួយ Streamable HTTP។ វាបង្ហាញការជូនដំណឹងអំពីវឌ្ឍនភាព និងការស្នើសុំធាតុបញ្ចូល។ Server ក៏រួមមានឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ ដើម្បីបង្ហាញការចាក់ព្រឹត្តិការណ៍ឡើងវិញ។ Client អន្តរកម្មមិនរក្សាទុក ID សម័យ ឬបន្តដំណើរការក្រោយការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។

ជាក់លាក់ គឺយើងអនុវត្ត server ដែលមានឧបករណ៍ agent សំខាន់ពីរ៖

- **Agent ធ្វើដំណើរ** - ធ្វើត្រាប់តាមសេវាកម្មកក់ការធ្វើដំណើរ ដោយបញ្ជាក់តម្លៃតាមរយៈការស្នើសុំធាតុបញ្ចូល
- **Agent ស្រាវជ្រាវ** - ធ្វើត្រាប់តាមលំហូរការងារស្រាវជ្រាវ ហើយរាយការណ៍ថាវាមិនសួរប្រភព ឬម៉ូដែលទេ

ឧបករណ៍ទាំងពីរបង្ហាញការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព។ ឧបករណ៍ធ្វើដំណើរក៏ស្នើសុំការបញ្ជាក់ពីមនុស្សតាមរយៈការស្នើសុំធាតុបញ្ចូលផងដែរ។ ឧបករណ៍ស្រាវជ្រាវជៀសវាងដោយចេតនានូវការធ្វើគំរូដែលផ្ដួចផ្ដើមដោយ server។ Server សម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្មគួរហៅអ្នកផ្ដល់ម៉ូដែលរបស់ខ្លួនដោយផ្ទាល់។

### គោលគំនិតសំខាន់ៗនៃការអនុវត្ត

ផ្នែកខាងក្រោមបង្ហាញពីការអនុវត្ត agent នៅផ្នែក server និងការគ្រប់គ្រងរបស់ host នៅផ្នែក client សម្រាប់សមត្ថភាពនីមួយៗ៖

#### ការផ្សាយជាបន្ត និងការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព - ស្ថានភាពភារកិច្ចពេលជាក់ស្ដែង

ការផ្សាយជាបន្តអនុញ្ញាតឱ្យ agent ផ្ដល់ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពពេលជាក់ស្ដែងក្នុងអំឡុងពេលភារកិច្ចយូរ ដោយធ្វើឱ្យអ្នកប្រើទទួលបានព័ត៌មានអំពីស្ថានភាពភារកិច្ច និងលទ្ធផលកណ្ដាល។

**ការអនុវត្តនៅផ្នែក Server (agent ផ្ញើការជូនដំណឹងអំពីវឌ្ឍនភាព):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**ការអនុវត្តនៅផ្នែក Client (host ទទួលការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### ការស្នើសុំធាតុបញ្ចូល - ស្នើសុំធាតុបញ្ចូលពីអ្នកប្រើ

ការស្នើសុំធាតុបញ្ចូលអនុញ្ញាតឱ្យ agent ស្នើសុំធាតុបញ្ចូលពីអ្នកប្រើកណ្ដាលពេលដំណើរការ។ វាចាំបាច់សម្រាប់ការបញ្ជាក់ ការបំភ្លឺ ឬការអនុម័តក្នុងអំឡុងពេលភារកិច្ចរយៈពេលយូរ។

**ការអនុវត្តនៅផ្នែក Server (agent ស្នើសុំការបញ្ជាក់):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**ការអនុវត្តនៅផ្នែក Client (host ផ្ដល់ callback សម្រាប់ការស្នើសុំធាតុបញ្ចូល):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### ការហៅម៉ូដែល

ឧបករណ៍ស្រាវជ្រាវក្នុងគំរូនេះជាការបង្ហាញពិធីការ មិនមែនជា AI researcher ទេ៖ វាធ្វើត្រាប់តាមវឌ្ឍនភាព ហើយរាយការណ៍យ៉ាងច្បាស់ថាមិនបានសួរប្រភព ឬម៉ូដែលទេ។ នៅពេល server ត្រូវការខ្លឹមសារដែលបង្កើតដោយម៉ូដែល សូមហៅអ្នកផ្ដល់សេវាដែលបានកំណត់រចនាសម្ព័ន្ធរបស់វាដោយផ្ទាល់។ មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ Agent Framework បច្ចុប្បន្នលែងណែនាំឱ្យបង្កើតការរួមបញ្ចូលការធ្វើគំរូ MCP ដែលផ្ដួចផ្ដើមដោយ server ថ្មីទៀតហើយ។

#### ការចាក់ព្រឹត្តិការណ៍ឡើងវិញជាមួយឃ្លាំងព្រឹត្តិការណ៍

Server បញ្ជូន `EventStore` ទៅកាន់ `MCPServer.streamable_http_app` ដើម្បីឱ្យ transport អាចចាក់ព្រឹត្តិការណ៍ដែលបានរក្សាទុកឡើងវិញ។ `SimpleEventStore` ស្ថិតក្នុងអង្គចងចាំ ហើយមានតែអំឡុងពេលដំណើរការរបស់ server ប៉ុណ្ណោះ។ Client SDK 2.x ក្នុងគំរូនេះមិនរក្សាទុក ID សម័យ ឬបន្តដំណើរការក្រោយការចាប់ផ្ដើមដំណើរការ client ឡើងវិញទេ។

**ការអនុវត្តឃ្លាំងព្រឹត្តិការណ៍ (server រក្សាស្ថានភាព session):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

កម្មវិធី host អាចភ្ជាប់ឡើងវិញ និងស្នើសុំការចាក់ឡើងវិញ នៅពេលវារក្សាទុកស្ថានភាព transport ដែលត្រូវការ។ គំរូនេះមិនអនុវត្តការរក្សាទុកស្ថានភាពនៅផ្នែក client ដោយចេតនាទេ។ កម្មវិធីសម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្មគួរប្រើវដ្តជីវិត SDK បច្ចុប្បន្ន និងឃ្លាំងភារកិច្ចធន់ទ្រាំ ជំនួសឱ្យការចម្លងលំនាំឯកសារ token ចាស់។

### រចនាសម្ព័ន្ធកូដ

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាពទី ៥៖</strong> ស្ថាបត្យកម្មប្រព័ន្ធ agent ផ្អែកលើ MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**ឯកសារសំខាន់ៗ:**

- **`server/server.py`** - MCP server ដែលមានការបញ្ជាក់ការធ្វើដំណើរ ការស្រាវជ្រាវធ្វើត្រាប់តាម ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព និងការផ្ទុកព្រឹត្តិការណ៍តាមជម្រើស
- **`client/client.py`** - Client អន្តរកម្ម MCP SDK 2.x ដែលប្រើ API បច្ចុប្បន្នសម្រាប់ Streamable HTTP វឌ្ឍនភាព និងការស្នើសុំធាតុបញ្ចូល
- **`client/long_running_client.py`** - ការបង្ហាញការជូនដំណឹងអំពីវឌ្ឍនភាពដែលមិនមានអន្តរកម្ម
- **`server/event_store.py`** - ការអនុវត្តឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ និង SQLite

## ការពង្រីកទៅជាទំនាក់ទំនង Multi-Agent លើ MCP

ការអនុវត្តខាងលើអាចពង្រីកទៅជាប្រព័ន្ធ multi-agent ដោយបង្កើនភាពឆ្លាតវៃ និងវិសាលភាពរបស់កម្មវិធី host៖

- **ការបំបែកភារកិច្ចដោយឆ្លាតវៃ**: Host វិភាគសំណើស្មុគស្មាញរបស់អ្នកប្រើ ហើយបំបែកវាជាភារកិច្ចរងសម្រាប់ agent ឯកទេសផ្សេងៗ
- **ការសម្របសម្រួលរវាង Server ច្រើន**: Host រក្សាការតភ្ជាប់ទៅ MCP server ច្រើន ដែលនីមួយៗបង្ហាញសមត្ថភាព agent ខុសៗគ្នា
- **ការគ្រប់គ្រងស្ថានភាពភារកិច្ច**: Host តាមដានវឌ្ឍនភាពឆ្លងកាត់ភារកិច្ច agent ដែលដំណើរការស្របគ្នាច្រើន ដោយគ្រប់គ្រងភាពអាស្រ័យ និងលំដាប់លំដោយ
- **ភាពធន់ និងការសាកល្បងម្ដងទៀត**: Host គ្រប់គ្រងការបរាជ័យ អនុវត្តតក្កវិជ្ជាសាកល្បងម្ដងទៀត និងបញ្ជូនភារកិច្ចទៅផ្លូវផ្សេង នៅពេល agent មិនអាចប្រើបាន
- **ការសំយោគលទ្ធផល**: Host បញ្ចូលលទ្ធផលពី agent ច្រើនឱ្យក្លាយជាលទ្ធផលចុងក្រោយដែលស៊ីសង្វាក់គ្នា

Host វិវត្តពី client សាមញ្ញទៅជាអ្នកសម្របសម្រួលឆ្លាតវៃ ដែលសម្របសម្រួលសមត្ថភាព agent ចែកចាយ ខណៈនៅតែប្រើមូលដ្ឋានពិធីការ MCP ដដែល។

## សេចក្ដីសន្និដ្ឋាន

ឧបករណ៍ MCP អាចបង្ហាញវឌ្ឍនភាព និងស្នើសុំធាតុបញ្ចូលពីអ្នកប្រើ ដោយមិនទទួលខុសត្រូវជំនួស host លើការផ្ដល់ម៉ូដែលទេ។ សូមកំណត់ស្ថានភាពរបស់ client/និង server ឱ្យច្បាស់ ហើយប្រើឃ្លាំងផ្ទុកធន់ទ្រាំ នៅពេលភារកិច្ចត្រូវនៅដដែលក្រោយដំណើរការចាប់ផ្ដើមឡើងវិញ។

## ការចាប់ផ្ដើមប្រើប្រាស់

ត្រៀមខ្លួនកសាងប្រព័ន្ធ agent2agent ផ្ទាល់ខ្លួនហើយឬនៅ? អនុវត្តតាមជំហានទាំងនេះ៖

### ១. ដំណើរការការបង្ហាញសាកល្បង

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**ពាក្យបញ្ជាដែលមានក្នុងរបៀបអន្តរកម្ម:**

- `travel_agent` - កក់ការធ្វើដំណើរដោយបញ្ជាក់តម្លៃតាមរយៈការស្នើសុំធាតុបញ្ចូល
- `research_agent` - ធ្វើត្រាប់តាមលំហូរការងារស្រាវជ្រាវ (មិនមានការសួរប្រភព ឬម៉ូដែលទេ)
- `list` - បង្ហាញឧបករណ៍ដែលមានទាំងអស់
- `help` - បង្ហាញជំនួយពាក្យបញ្ជាលម្អិត
- `quit` - ចាកចេញពី client

ដំណើរការការបង្ហាញវឌ្ឍនភាពខ្លីនៅក្នុង terminal ផ្សេងដោយប្រើ៖

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

ឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំនឹងបាត់បង់នៅពេល server ឈប់ដំណើរការ។ គំរូនេះមិនបន្ត client ក្រោយការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។

### ២. ស្វែងយល់ និងពង្រីក

- **ស្វែងយល់ពីឧទាហរណ៍**: សូមពិនិត្យមើល [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **ចូលរួមសហគមន៍**: ចូលរួមការពិភាក្សាអំពី MCP នៅលើ GitHub
- **សាកល្បង**: ចាប់ផ្ដើមពីឧបករណ៍សាមញ្ញមួយ ហើយបន្ថែមការជូនដំណឹងអំពីវឌ្ឍនភាព ការស្នើសុំធាតុបញ្ចូល និងការសម្របសម្រួល multi-agent

នេះបង្ហាញពីរបៀបដែល MCP អនុញ្ញាតឱ្យភ្នាក់ងារឆ្លាតវៃមានឥរិយាបថឆ្លាតវៃ ខណៈពេលដែលរក្សាភាពសាមញ្ញដោយផ្អែកលើឧបករណ៍។

ជារួម លក្ខណៈបច្ចេកទេសនៃពិធីការ MCP កំពុងវិវឌ្ឍយ៉ាងឆាប់រហ័ស។ អ្នកអានត្រូវបានណែនាំឱ្យពិនិត្យមើលគេហទំព័រឯកសារផ្លូវការ ដើម្បីទទួលបានព័ត៌មានថ្មីៗបំផុត - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->