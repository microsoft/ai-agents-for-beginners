# GitHub MCP 서버 예제

## 설명

Microsoft Reactor에서 개최한 AI Agents Hackathon을 위해 제작된 데모입니다.

이 도구는 사용자의 GitHub 저장소를 기반으로 해커톤 프로젝트를 추천하는 데 사용됩니다.
다음과 같이 진행됩니다.

1. **GitHub 에이전트** - GitHub MCP 서버를 사용하여 저장소와 저장소에 관한 정보를 가져옵니다.
2. **해커톤 에이전트** - GitHub 에이전트의 데이터를 바탕으로 사용자의 프로젝트, 사용 언어, AI Agents Hackathon의 프로젝트 트랙을 고려해 창의적인 해커톤 프로젝트 아이디어를 제안합니다.
3. **이벤트 에이전트** - 해커톤 에이전트의 제안을 바탕으로 AI Agent Hackathon 시리즈 중 관련 이벤트를 추천합니다.
## 코드 실행하기 

### 종속성 설치

이 선택 사항인 Chainlit UI는 Chainlit의 기본 제공 MCP 통합 기능을 사용합니다. Chainlit
2.12.0은 현재 `mcp<2`을 요구하지만, 과정의 다른 MCP 샘플은
MCP SDK 2.3.0을 사용합니다. 이 데모는 별도의 가상 환경에서 실행하세요.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 환경 변수

이 데모는 Microsoft Agent Framework, Azure OpenAI Service, GitHub MCP 서버, Azure AI Search를 사용합니다.

이러한 도구를 사용하려면 적절한 환경 변수가 설정되어 있는지 확인하세요.

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit 서버 실행하기

MCP 서버에 연결하기 위해 이 데모는 채팅 인터페이스로 Chainlit을 사용합니다. 

서버를 실행하려면 터미널에서 다음 명령을 사용하세요.

```bash
chainlit run app.py -w
```

그러면 `localhost:8000`에서 Chainlit 서버가 시작되고 Azure AI Search 인덱스에 `event-descriptions.md` 콘텐츠가 채워집니다. 

## MCP 서버에 연결하기

GitHub MCP 서버에 연결하려면 "Type your message here.." 채팅 상자 아래에 있는 "플러그" 아이콘을 선택하세요.

![MCP 연결](../../../../../translated_images/ko/mcp-chainlit-1.7ed66d648e3cfb28.webp)

그런 다음 "Connect an MCP"를 클릭하여 GitHub MCP 서버에 연결하는 명령을 추가할 수 있습니다.

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]"을 실제 개인 액세스 토큰으로 바꾸세요. 

연결한 후 플러그 아이콘 옆에 (1)이 표시되면 연결된 것입니다. 표시되지 않으면 `chainlit run app.py -w`을 사용해 chainlit 서버를 다시 시작해 보세요.

## 데모 사용하기 

해커톤 프로젝트를 추천하는 에이전트 워크플로를 시작하려면 다음과 같은 메시지를 입력하세요. 

"GitHub 사용자 koreyspace를 위한 해커톤 프로젝트를 추천해 줘"

라우터 에이전트가 요청을 분석하고 쿼리를 처리하는 데 가장 적합한 에이전트 조합(GitHub, 해커톤, 이벤트)을 결정합니다. 에이전트들은 GitHub 저장소 분석, 프로젝트 아이디어 구상, 관련 기술 이벤트를 바탕으로 종합적인 추천을 제공하기 위해 함께 작동합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->