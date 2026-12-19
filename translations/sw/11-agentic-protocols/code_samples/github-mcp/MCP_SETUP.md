# Mwongozo wa Ujumuishaji wa Seva ya MCP

## Masharti ya Awali
- Node.js imesakinishwa (toleo la 14 au la juu zaidi)
- Kidhibiti cha vifurushi cha npm
- Mazingira ya Python yenye vitegemezi vinavyohitajika

## Hatua za Usanidi

1. **Sakinisha Kifurushi cha Seva ya MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Anzisha Seva ya MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Seva inapaswa kuanza na kuonyesha URL ya muunganisho.

3. **Thibitisha Muunganisho**
   - Tafuta aikoni ya plagi (🔌) katika kiolesura chako cha Chainlit
   - Nambari (1) inapaswa kuonekana karibu na aikoni ya plagi kuashiria kuwa muunganisho umefanikiwa
   - Dashibodi inapaswa kuonyesha: "GitHub plugin setup completed successfully" (pamoja na mistari mingine ya hali)

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

1. **Mgongano wa Lango**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Suluhisho: Badilisha lango kwa kutumia:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Matatizo ya Uthibitishaji**
   - Hakikisha kuwa vitambulisho vya GitHub vimesanidiwa ipasavyo
   - Hakikisha faili ya .env ina tokeni zinazohitajika
   - Thibitisha ufikiaji wa GitHub API

3. **Muunganisho Umeshindwa**
   - Thibitisha kuwa seva inaendeshwa kwenye lango linalotarajiwa
   - Angalia mipangilio ya ngome
   - Thibitisha kuwa mazingira ya Python yana vifurushi vinavyohitajika

## Uthibitishaji wa Muunganisho

Seva yako ya MCP imeunganishwa ipasavyo wakati:
1. Dashibodi inaonyesha "GitHub plugin setup completed successfully"
2. Kumbukumbu za muunganisho zinaonyesha "✓ MCP Connection Status: Active"
3. Amri za GitHub zinafanya kazi katika kiolesura cha gumzo

## Vigezo vya Mazingira

Vinavyohitajika katika faili yako ya .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Kujaribu Muunganisho

Tuma ujumbe huu wa majaribio kwenye gumzo:
```
Show me the repositories for username: [GitHub Username]
```
Jibu lililofanikiwa litaonyesha maelezo ya hazina.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->