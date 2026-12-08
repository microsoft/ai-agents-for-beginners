# ការកសាងប្រព័ន្ធទំនាក់ទំនងភ្នាក់ងារទៅភ្នាក់ងារដោយប្រើ MCP

> ឧទាហរណ៍នេះប្រើ MCP Python SDK 2.3.0 ដើម្បីបង្ហាញ Streamable HTTP ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព ការស្នើសុំព័ត៌មានពីមនុស្ស និងឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ។ វាមិនរក្សាទុកសម័យរបស់ client ឆ្លងកាត់ការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។ មិនប្រើការយកគំរូដែលចាប់ផ្ដើមដោយ server ទេ; ភ្ជាប់អ្នកផ្ដល់ម៉ូដែលដោយផ្ទាល់ នៅពេល server ត្រូវការមាតិកាដែលបង្កើតដោយម៉ូដែល។

MCP ផ្ដល់វិធីស្តង់ដារមួយឱ្យ host ភ្ជាប់ទៅកាន់ tools និងទិន្នន័យ។ គំរូនេះផ្ដោតលើទម្រង់ SDK បច្ចុប្បន្នសម្រាប់ Streamable HTTP ការជូនដំណឹងអំពីវឌ្ឍនភាព និងការស្នើសុំព័ត៌មាន។ សម្រាប់ការណែនាំអំពីការរួមបញ្ចូល Agent Framework បច្ចុប្បន្ន សូមមើល [មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)។

client ឯករាជ្យប្រើ `ClientSession` ដើម្បីបង្ហាញការហៅត្រឡប់នៃវឌ្ឍនភាព និងការស្នើសុំព័ត៌មាននៅកម្រិត protocol ដោយផ្ទាល់។ នេះខុសពីការបញ្ចូល session កម្រិតទាបទៅក្នុង MCP tool របស់ Agent Framework; សម្រាប់ MCP tools ដែលគ្រប់គ្រងដោយ framework សូមប្រើវដ្តជីវិត `mcp.Client` កម្រិតខ្ពស់ដែលបានពិពណ៌នាក្នុងមគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ។

## ការយល់ច្រឡំអំពី Agent/Tool

នៅពេលអ្នកអភិវឌ្ឍន៍កាន់តែច្រើនស្វែងយល់អំពី tools ដែលមានអាកប្បកិរិយាបែបភ្នាក់ងារ (ដំណើរការរយៈពេលយូរ អាចត្រូវការព័ត៌មានបន្ថែមក្នុងពេលដំណើរការ។ល។) ការយល់ច្រឡំទូទៅមួយគឺថា MCP មិនស័ក្តិសមជាចម្បង ដោយសារតែឧទាហរណ៍ដំបូងៗនៃ primitive tools របស់វាផ្ដោតលើទម្រង់សំណើ-ការឆ្លើយតបសាមញ្ញ។

MCP tools អាចគាំទ្រអាកប្បកិរិយាភ្នាក់ងារដែលដំណើរការយូរ នៅពេល host និង server អនុវត្តមុខងារ protocol ដែលពាក់ព័ន្ធ៖

- **ការផ្សាយជាបន្ត និងលទ្ធផលមួយផ្នែក**: ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពភ្លាមៗក្នុងអំឡុងពេលប្រតិបត្តិការ
- **ការចាក់ព្រឹត្តិការណ៍ឡើងវិញ**: server អាចផ្ដល់ឃ្លាំងព្រឹត្តិការណ៍សម្រាប់ដំណើរការភ្ជាប់ឡើងវិញដែលគាំទ្រ; ឃ្លាំងរបស់គំរូនេះស្ថិតក្នុងអង្គចងចាំ និងមិនអាចរក្សាទុកជាអចិន្ត្រៃយ៍បានទេ។
- **ភាពធន់**: ធនធានជាប់លាប់អាចរក្សាស្ថានភាពកិច្ចការឆ្លងកាត់ការចាប់ផ្ដើម server ឡើងវិញ នៅពេលមានឃ្លាំងផ្ទុកទិន្នន័យជាប់លាប់គាំទ្រ។
- **អន្តរកម្មច្រើនជុំ**: ការស្នើសុំព័ត៌មានអនុញ្ញាតឱ្យ server ស្នើសុំព័ត៌មានពីមនុស្ស។ សម្រាប់មាតិកាដែលបង្កើតដោយម៉ូដែល សូមហៅអ្នកផ្ដល់សេវាដោយផ្ទាល់ ជំនួសឱ្យការចាប់ផ្ដើមការរួមបញ្ចូលការយកគំរូថ្មីដែលចាប់ផ្ដើមដោយ server។

មុខងារទាំងនេះអាចផ្សំចូលគ្នាដើម្បីបើកដំណើរការកម្មវិធីភ្នាក់ងារស្មុគស្មាញ និងកម្មវិធីពហុភ្នាក់ងារ ដែលដាក់ឱ្យដំណើរការទាំងអស់លើ protocol MCP។

សម្រាប់ជាឯកសារយោង យើងនឹងហៅភ្នាក់ងារថាជា "tool" ដែលមាននៅលើ MCP server។ នេះបញ្ជាក់ថាមានកម្មវិធី host មួយដែលអនុវត្ត MCP client ដើម្បីបង្កើត session ជាមួយ MCP server ហើយអាចហៅភ្នាក់ងារនោះបាន។

## អ្វីដែលធ្វើឱ្យ MCP Tool មានលក្ខណៈ "បែបភ្នាក់ងារ"?

មុនពេលចាប់ផ្ដើមអនុវត្ត សូមកំណត់សមត្ថភាពហេដ្ឋារចនាសម្ព័ន្ធដែលចាំបាច់ដើម្បីគាំទ្រភ្នាក់ងារដែលដំណើរការយូរ។

> យើងនឹងកំណត់ភ្នាក់ងារថាជាអង្គភាពដែលអាចដំណើរការដោយស្វ័យភាពក្នុងរយៈពេលយូរ និងអាចដោះស្រាយកិច្ចការស្មុគស្មាញដែលអាចត្រូវការអន្តរកម្មច្រើនដង ឬការកែតម្រូវផ្អែកលើមតិកែលម្អភ្លាមៗ។

### 1. ការផ្សាយជាបន្ត និងលទ្ធផលមួយផ្នែក

ទម្រង់សំណើ-ការឆ្លើយតបបែបប្រពៃណីមិនស័ក្តិសមនឹងកិច្ចការដែលដំណើរការយូរទេ។ ភ្នាក់ងារត្រូវផ្ដល់៖

- ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពភ្លាមៗ
- លទ្ធផលកណ្ដាល

**ការគាំទ្ររបស់ MCP**: ការជូនដំណឹងអំពីការធ្វើបច្ចុប្បន្នភាពធនធានអនុញ្ញាតឱ្យផ្សាយលទ្ធផលមួយផ្នែកជាបន្ត ប៉ុន្តែត្រូវរៀបចំការរចនាយ៉ាងប្រុងប្រយ័ត្ន ដើម្បីជៀសវាងការប៉ះទង្គិចជាមួយគំរូសំណើ/ការឆ្លើយតប 1:1 របស់ JSON-RPC។

| មុខងារ                    | ករណីប្រើប្រាស់                                                                                                                                                                       | ការគាំទ្ររបស់ MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពភ្លាមៗ | អ្នកប្រើស្នើកិច្ចការផ្លាស់ប្ដូរ codebase។ ភ្នាក់ងារផ្សាយវឌ្ឍនភាព៖ "10% - កំពុងវិភាគ dependencies... 25% - កំពុងបម្លែងឯកសារ TypeScript... 50% - កំពុងធ្វើបច្ចុប្បន្នភាព imports..."          | ✅ ការជូនដំណឹងអំពីវឌ្ឍនភាព                                                                  |
| លទ្ធផលមួយផ្នែក            | កិច្ចការ "បង្កើតសៀវភៅ" ផ្សាយលទ្ធផលមួយផ្នែក ឧ. 1) គ្រោងសាច់រឿង 2) បញ្ជីជំពូក 3) ជំពូកនីមួយៗនៅពេលបញ្ចប់។ Host អាចពិនិត្យ បោះបង់ ឬបង្វែរទិសដៅនៅដំណាក់កាលណាមួយ។ | ✅ ការជូនដំណឹងអាចត្រូវបាន "ពង្រីក" ដើម្បីរួមបញ្ចូលលទ្ធផលមួយផ្នែក សូមមើលសំណើនៅលើ PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាព 1:</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែលភ្នាក់ងារ MCP ផ្សាយការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពភ្លាមៗ និងលទ្ធផលមួយផ្នែកទៅកាន់កម្មវិធី host ក្នុងអំឡុងពេលកិច្ចការដែលដំណើរការយូរ ដោយអនុញ្ញាតឱ្យអ្នកប្រើតាមដានការប្រតិបត្តិបានភ្លាមៗ។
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

### 2. សមត្ថភាពបន្តឡើងវិញ

ភ្នាក់ងារត្រូវដោះស្រាយការរំខានបណ្ដាញដោយរលូន៖

- ភ្ជាប់ឡើងវិញបន្ទាប់ពី client ផ្ដាច់
- បន្តពីកន្លែងដែលបានឈប់ (ការបញ្ជូនសារឡើងវិញ)

**ការគាំទ្ររបស់ MCP**: Streamable HTTP អាចចាក់ព្រឹត្តិការណ៍ដែលបានរក្សាទុកឡើងវិញ នៅពេល server ផ្ដល់ឃ្លាំងព្រឹត្តិការណ៍។ `SimpleEventStore` របស់ repository នេះស្ថិតក្នុងអង្គចងចាំ ដូច្នេះមាតិកានឹងបាត់បង់នៅពេល server ឈប់ដំណើរការ។ ឧទាហរណ៍ client SDK 2.x នៅទីនេះគ្របដណ្ដប់លើការតភ្ជាប់ដែលកំពុងសកម្ម; វាមិនរក្សាទុក session IDs របស់ client ឬបន្តដំណើរការ client បន្ទាប់ពីចាប់ផ្ដើមឡើងវិញទេ។

| មុខងារ      | ករណីប្រើប្រាស់                                                                                                                                                   | ការគាំទ្ររបស់ MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| ការចាក់ព្រឹត្តិការណ៍ឡើងវិញ | Client ភ្ជាប់ឡើងវិញ ខណៈ server នៅដំណើរការ ហើយស្នើសុំព្រឹត្តិការណ៍បន្ទាប់ពី ID ព្រឹត្តិការណ៍ដែលបានរក្សាទុក។ | ✅ Streamable HTTP អាចចាក់ព្រឹត្តិការណ៍ឡើងវិញ នៅពេលបានកំណត់រចនាសម្ព័ន្ធឃ្លាំងព្រឹត្តិការណ៍; គំរូនេះប្រើការផ្ទុកក្នុងអង្គចងចាំ។ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាព 2:</strong> ដ្យាក្រាមនេះបង្ហាញពីទម្រង់ចាក់ព្រឹត្តិការណ៍ឡើងវិញនៅផ្នែក server។ ឃ្លាំងក្នុងអង្គចងចាំរបស់គំរូនេះមិននៅសល់ក្រោយការចាប់ផ្ដើម server ឡើងវិញទេ ហើយ client របស់វាក៏មិនរក្សាទុកស្ថានភាព session ដែរ។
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

### 3. ភាពធន់

ភ្នាក់ងារដែលដំណើរការយូរត្រូវការស្ថានភាពជាប់លាប់៖

- លទ្ធផលនៅសល់ក្រោយការចាប់ផ្ដើម server ឡើងវិញ
- អាចទាញយកស្ថានភាពបានពីក្រៅដំណើរការ
- តាមដានវឌ្ឍនភាពឆ្លងកាត់ session នានា

**ការគាំទ្ររបស់ MCP**: ឥឡូវនេះ MCP គាំទ្រប្រភេទត្រឡប់ជា Resource link សម្រាប់ការហៅ tool។ បច្ចុប្បន្ន ទម្រង់មួយដែលអាចប្រើបានគឺរចនា tool ឱ្យបង្កើត resource ហើយត្រឡប់ resource link ភ្លាមៗ។ Tool អាចបន្តដោះស្រាយកិច្ចការនៅផ្ទៃខាងក្រោយ និងធ្វើបច្ចុប្បន្នភាព resource។ ជាវេន client អាចជ្រើសរើសស្ទង់ស្ថានភាពរបស់ resource នេះ ដើម្បីទទួលបានលទ្ធផលមួយផ្នែក ឬពេញលេញ (អាស្រ័យលើការធ្វើបច្ចុប្បន្នភាព resource ដែល server ផ្ដល់) ឬជាវ resource ដើម្បីទទួលការជូនដំណឹងអំពីការធ្វើបច្ចុប្បន្នភាព។

ដែនកំណត់មួយនៅទីនេះគឺ ការស្ទង់ resources ឬជាវការធ្វើបច្ចុប្បន្នភាពអាចប្រើប្រាស់ធនធាន និងមានផលប៉ះពាល់នៅពេលដំណើរការក្នុងទំហំធំ។ មានសំណើសហគមន៍ដែលកំពុងបើកចំហ (រួមទាំង #992) ដែលកំពុងស្វែងយល់ពីលទ្ធភាពនៃការបញ្ចូល webhooks ឬ triggers ដែល server អាចហៅ ដើម្បីជូនដំណឹងកម្មវិធី client/host អំពីការធ្វើបច្ចុប្បន្នភាព។

| មុខងារ    | ករណីប្រើប្រាស់                                                                                                                                        | ការគាំទ្ររបស់ MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| ភាពធន់ | Server គាំងក្នុងអំឡុងពេលកិច្ចការផ្លាស់ប្ដូរទិន្នន័យ។ លទ្ធផល និងវឌ្ឍនភាពនៅសល់ក្រោយការចាប់ផ្ដើមឡើងវិញ; client អាចពិនិត្យស្ថានភាព និងបន្តពី resource ជាប់លាប់។ | ✅ Resource links ជាមួយការផ្ទុកជាប់លាប់ និងការជូនដំណឹងអំពីស្ថានភាព |

បច្ចុប្បន្ន ទម្រង់ទូទៅមួយគឺរចនា tool ឱ្យបង្កើត resource ហើយត្រឡប់ resource link ភ្លាមៗ។ Tool អាចដោះស្រាយកិច្ចការនៅផ្ទៃខាងក្រោយ ផ្ញើការជូនដំណឹង resource ដែលបម្រើជាការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព ឬរួមបញ្ចូលលទ្ធផលមួយផ្នែក និងធ្វើបច្ចុប្បន្នភាពមាតិកាក្នុង resource តាមតម្រូវការ។

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាព 3:</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែលភ្នាក់ងារ MCP ប្រើ resources ជាប់លាប់ និងការជូនដំណឹងអំពីស្ថានភាព ដើម្បីធានាថាកិច្ចការដែលដំណើរការយូរនៅសល់ក្រោយការចាប់ផ្ដើម server ឡើងវិញ ដោយអនុញ្ញាតឱ្យ client ពិនិត្យវឌ្ឍនភាព និងទាញយកលទ្ធផលបាន សូម្បីតែក្រោយមានបញ្ហាក៏ដោយ។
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

### 4. អន្តរកម្មច្រើនជុំ

ភ្នាក់ងារជារឿយៗត្រូវការព័ត៌មានបន្ថែមក្នុងអំឡុងពេលដំណើរការ៖

- ការបញ្ជាក់បន្ថែម ឬការអនុម័តពីមនុស្ស
- ជំនួយ AI សម្រាប់ការសម្រេចចិត្តស្មុគស្មាញ
- ការកែតម្រូវប៉ារ៉ាម៉ែត្រដោយថាមវន្ត

**ការគាំទ្ររបស់ MCP**: ការស្នើសុំព័ត៌មានគាំទ្រការបញ្ចូលព័ត៌មានពីមនុស្ស។ មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ Agent Framework លែងណែនាំឱ្យបង្កើតការរួមបញ្ចូលការយកគំរូថ្មីដែលចាប់ផ្ដើមដោយ server; ហៅអ្នកផ្ដល់ម៉ូដែលដោយផ្ទាល់ពី server នៅពេលត្រូវការមាតិកាដែលបង្កើតដោយ AI។

| មុខងារ                 | ករណីប្រើប្រាស់                                                                                                                                     | ការគាំទ្ររបស់ MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| អន្តរកម្មច្រើនជុំ | ភ្នាក់ងារកក់ការធ្វើដំណើរស្នើសុំការបញ្ជាក់តម្លៃពីអ្នកប្រើ មុននឹងបញ្ចប់ប្រតិបត្តិការកក់។ | ✅ ការស្នើសុំព័ត៌មានសម្រាប់ការបញ្ចូលព័ត៌មានពីមនុស្ស |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាព 4:</strong> ដ្យាក្រាមនេះបង្ហាញពីរបៀបដែល MCP server អាចស្នើសុំព័ត៌មានពីមនុស្សក្នុងអំឡុងពេលដំណើរការ; ការហៅម៉ូដែលនៅតែជាការទទួលខុសត្រូវរបស់កម្មវិធី/អ្នកផ្ដល់សេវា។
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

## ការអនុវត្តភ្នាក់ងារដែលដំណើរការយូរលើ MCP - ទិដ្ឋភាពទូទៅនៃកូដ

គំរូនេះប្រើ MCP Python SDK 2.3.0 ជាមួយ Streamable HTTP។ វាបង្ហាញការជូនដំណឹងអំពីវឌ្ឍនភាព និងការស្នើសុំព័ត៌មាន; server ក៏រួមបញ្ចូលឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ ដើម្បីបង្ហាញការចាក់ព្រឹត្តិការណ៍ឡើងវិញ។ Client អន្តរកម្មមិនរក្សាទុក session IDs ឬបន្តដំណើរការក្រោយការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។

ជាក់លាក់ជាងនេះ យើងអនុវត្ត server ដែលមាន tools ភ្នាក់ងារសំខាន់ពីរ៖

- **ភ្នាក់ងារធ្វើដំណើរ** - ក្លែងធ្វើសេវាកម្មកក់ការធ្វើដំណើរ ជាមួយការបញ្ជាក់តម្លៃតាមរយៈការស្នើសុំព័ត៌មាន
- **ភ្នាក់ងារស្រាវជ្រាវ** - ក្លែងធ្វើលំហូរការងារស្រាវជ្រាវ និងរាយការណ៍ថាវាមិនបានសាកសួរប្រភព ឬម៉ូដែលទេ

Tools ទាំងពីរបង្ហាញការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព។ Tool ធ្វើដំណើរក៏ស្នើសុំការបញ្ជាក់ពីមនុស្សតាមរយៈការស្នើសុំព័ត៌មានផងដែរ។ Tool ស្រាវជ្រាវចៀសវាងការយកគំរូដែលចាប់ផ្ដើមដោយ server ដោយចេតនា; server សម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្មគួរហៅអ្នកផ្ដល់ម៉ូដែលរបស់ខ្លួនដោយផ្ទាល់។

### គោលគំនិតសំខាន់ៗនៃការអនុវត្ត

ផ្នែកខាងក្រោមបង្ហាញការអនុវត្តភ្នាក់ងារនៅផ្នែក server និងការដោះស្រាយនៅផ្នែក host របស់ client សម្រាប់សមត្ថភាពនីមួយៗ៖

#### ការផ្សាយជាបន្ត និងការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព - ស្ថានភាពកិច្ចការភ្លាមៗ

ការផ្សាយជាបន្តអនុញ្ញាតឱ្យភ្នាក់ងារផ្ដល់ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាពភ្លាមៗក្នុងអំឡុងពេលកិច្ចការដែលដំណើរការយូរ ដោយធ្វើឱ្យអ្នកប្រើដឹងអំពីស្ថានភាពកិច្ចការ និងលទ្ធផលកណ្ដាល។

**ការអនុវត្តនៅផ្នែក Server (ភ្នាក់ងារផ្ញើការជូនដំណឹងអំពីវឌ្ឍនភាព):**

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

#### ការស្នើសុំព័ត៌មាន - ស្នើសុំព័ត៌មានពីអ្នកប្រើ

ការស្នើសុំព័ត៌មានអនុញ្ញាតឱ្យភ្នាក់ងារស្នើសុំព័ត៌មានពីអ្នកប្រើក្នុងអំឡុងពេលដំណើរការ។ វាចាំបាច់សម្រាប់ការបញ្ជាក់ ការស្រាយបំភ្លឺ ឬការអនុម័តក្នុងអំឡុងពេលកិច្ចការដែលដំណើរការយូរ។

**ការអនុវត្តនៅផ្នែក Server (ភ្នាក់ងារស្នើសុំការបញ្ជាក់):**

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

**ការអនុវត្តនៅផ្នែក Client (host ផ្ដល់ការហៅត្រឡប់សម្រាប់ការស្នើសុំព័ត៌មាន):**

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

Tool ស្រាវជ្រាវក្នុងគំរូនេះគឺជាការបង្ហាញ protocol មួយ មិនមែនជាអ្នកស្រាវជ្រាវ AI ទេ៖ វាក្លែងធ្វើវឌ្ឍនភាព ហើយរាយការណ៍យ៉ាងច្បាស់ថាវាមិនបានសាកសួរប្រភព ឬម៉ូដែលទេ។ នៅពេល server ត្រូវការមាតិកាដែលបង្កើតដោយម៉ូដែល សូមហៅអ្នកផ្ដល់សេវាដែលបានកំណត់រចនាសម្ព័ន្ធរបស់វាដោយផ្ទាល់។ មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ Agent Framework បច្ចុប្បន្នលែងណែនាំឱ្យបង្កើតការរួមបញ្ចូល MCP sampling ថ្មីដែលចាប់ផ្ដើមដោយ server។

#### ការចាក់ព្រឹត្តិការណ៍ឡើងវិញដោយប្រើឃ្លាំងព្រឹត្តិការណ៍

Server បញ្ជូន `EventStore` ទៅកាន់ `MCPServer.streamable_http_app` ដើម្បីឱ្យ transport អាចចាក់ព្រឹត្តិការណ៍ដែលបានរក្សាទុកឡើងវិញ។ `SimpleEventStore` ស្ថិតក្នុងអង្គចងចាំ ហើយមានតែអំឡុងពេលដំណើរការ server ប៉ុណ្ណោះ។ Client SDK 2.x ក្នុងគំរូនេះមិនរក្សាទុក session IDs ឬបន្តដំណើរការក្រោយការចាប់ផ្ដើមដំណើរការ client ឡើងវិញទេ។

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

កម្មវិធី host អាចភ្ជាប់ឡើងវិញ និងស្នើសុំការចាក់ឡើងវិញ នៅពេលវារក្សាទុកស្ថានភាព transport ដែលត្រូវការ។ គំរូនេះមិនអនុវត្តការរក្សាទុកស្ថានភាពនៅផ្នែក client ដោយចេតនាទេ; កម្មវិធីសម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្មគួរប្រើវដ្តជីវិត SDK បច្ចុប្បន្ន និងឃ្លាំងកិច្ចការជាប់លាប់ ជាជាងចម្លងទម្រង់ឯកសារ token ចាស់។

### ការរៀបចំកូដ

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>រូបភាព 5:</strong> ស្ថាបត្យកម្មប្រព័ន្ធភ្នាក់ងារដែលផ្អែកលើ MCP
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

**ឯកសារសំខាន់ៗ៖**

- **`server/server.py`** - MCP server ដែលមានការបញ្ជាក់ការធ្វើដំណើរ ការស្រាវជ្រាវក្លែងធ្វើ ការធ្វើបច្ចុប្បន្នភាពវឌ្ឍនភាព និងការផ្ទុកព្រឹត្តិការណ៍ជាជម្រើស
- **`client/client.py`** - MCP SDK 2.x client អន្តរកម្មដែលប្រើ API បច្ចុប្បន្នរបស់ Streamable HTTP វឌ្ឍនភាព និងការស្នើសុំព័ត៌មាន
- **`client/long_running_client.py`** - ការបង្ហាញការជូនដំណឹងអំពីវឌ្ឍនភាពដោយមិនមានអន្តរកម្ម
- **`server/event_store.py`** - ការអនុវត្តឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំ និង SQLite

## ពង្រីកទៅជាទំនាក់ទំនងពហុភ្នាក់ងារលើ MCP

ការអនុវត្តខាងលើអាចពង្រីកទៅជាប្រព័ន្ធពហុភ្នាក់ងារ ដោយពង្រឹងភាពឆ្លាតវៃ និងវិសាលភាពរបស់កម្មវិធី host៖

- **ការបែងចែកកិច្ចការឆ្លាតវៃ**: Host វិភាគសំណើអ្នកប្រើដែលស្មុគស្មាញ ហើយបំបែកវាជាកិច្ចការរងសម្រាប់ភ្នាក់ងារឯកទេសផ្សេងៗ
- **ការសម្របសម្រួលពហុ Server**: Host រក្សាការតភ្ជាប់ទៅកាន់ MCP servers ច្រើន ដែលនីមួយៗបង្ហាញសមត្ថភាពភ្នាក់ងារផ្សេងៗគ្នា
- **ការគ្រប់គ្រងស្ថានភាពកិច្ចការ**: Host តាមដានវឌ្ឍនភាពឆ្លងកាត់កិច្ចការភ្នាក់ងារដំណាលគ្នាច្រើន ដោយគ្រប់គ្រងភាពអាស្រ័យ និងលំដាប់ដំណើរការ
- **ភាពធន់ និងការសាកល្បងឡើងវិញ**: Host គ្រប់គ្រងការបរាជ័យ អនុវត្តតក្កវិជ្ជាសាកល្បងឡើងវិញ និងបញ្ជូនកិច្ចការទៅកន្លែងផ្សេង នៅពេលភ្នាក់ងារមិនអាចប្រើបាន
- **ការសំយោគលទ្ធផល**: Host រួមបញ្ចូលលទ្ធផលពីភ្នាក់ងារច្រើនទៅជាលទ្ធផលចុងក្រោយដែលមានភាពស៊ីសង្វាក់គ្នា

Host វិវត្តពី client សាមញ្ញទៅជាអ្នករៀបចំសម្របសម្រួលដ៏ឆ្លាតវៃ ដែលសម្របសម្រួលសមត្ថភាពភ្នាក់ងារចែកចាយ ខណៈរក្សាមូលដ្ឋាន protocol MCP ដដែល។

## សេចក្ដីសន្និដ្ឋាន

MCP tools អាចបង្ហាញវឌ្ឍនភាព និងស្នើសុំព័ត៌មានពីអ្នកប្រើ ដោយមិនទទួលបន្ទុកជំនួស host លើការទទួលខុសត្រូវផ្នែកអ្នកផ្ដល់ម៉ូដែលរបស់វា។ កំណត់ស្ថានភាព client/server ឱ្យច្បាស់លាស់ ហើយប្រើឃ្លាំងផ្ទុកជាប់លាប់ នៅពេលកិច្ចការត្រូវនៅសល់ក្រោយការចាប់ផ្ដើមដំណើរការឡើងវិញ។

## ចាប់ផ្ដើមប្រើ

ត្រៀមបង្កើតប្រព័ន្ធ agent2agent ផ្ទាល់ខ្លួនហើយឬនៅ? អនុវត្តតាមជំហានទាំងនេះ៖

### 1. ដំណើរការការបង្ហាញសាកល្បង

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**ពាក្យបញ្ជាដែលអាចប្រើបានក្នុងរបៀបអន្តរកម្ម៖**

- `travel_agent` - កក់ការធ្វើដំណើរ ដោយបញ្ជាក់តម្លៃតាមរយៈការស្នើសុំព័ត៌មាន
- `research_agent` - ក្លែងធ្វើលំហូរការងារស្រាវជ្រាវ (មិនសាកសួរប្រភព ឬម៉ូដែលទេ)
- `list` - បង្ហាញ tools ដែលមានទាំងអស់
- `help` - បង្ហាញជំនួយលម្អិតអំពីពាក្យបញ្ជា
- `quit` - ចេញពី client

ដំណើរការការបង្ហាញវឌ្ឍនភាពខ្លីនៅក្នុង terminal ផ្សេងទៀត ដោយប្រើ៖

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

ឃ្លាំងព្រឹត្តិការណ៍ក្នុងអង្គចងចាំនឹងបាត់បង់នៅពេល server ឈប់ដំណើរការ។ គំរូនេះមិនបន្ត client ឡើងវិញក្រោយការចាប់ផ្ដើមដំណើរការឡើងវិញទេ។

### 2. ស្វែងយល់ និងពង្រីក

- **ស្វែងយល់ពីឧទាហរណ៍**: សូមមើល [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) នេះ
- **ចូលរួមសហគមន៍**: ចូលរួមការពិភាក្សាអំពី MCP នៅលើ GitHub
- **សាកល្បង**: ចាប់ផ្ដើមជាមួយ tool សាមញ្ញមួយ ហើយបន្ថែមការជូនដំណឹងអំពីវឌ្ឍនភាព ការស្នើសុំព័ត៌មាន និងការសម្របសម្រួលពហុភ្នាក់ងារ

នេះបង្ហាញពីរបៀបដែល MCP អាចឱ្យភ្នាក់ងារឆ្លាតវៃមានឥរិយាបថឆ្លាតវៃ ខណៈពេលដែលរក្សាភាពសាមញ្ញដោយផ្អែកលើឧបករណ៍។

សរុបមក លក្ខណៈបច្ចេកទេសនៃពិធីការ MCP កំពុងវិវឌ្ឍយ៉ាងឆាប់រហ័ស។ អ្នកអានត្រូវបានលើកទឹកចិត្តឱ្យពិនិត្យមើលគេហទំព័រឯកសារផ្លូវការសម្រាប់បច្ចុប្បន្នភាពថ្មីៗបំផុត - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->