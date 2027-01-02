# Github MCP 서버 예제

## 설명

Microsoft Reactor에서 개최한 AI Agents Hackathon을 위해 만든 데모입니다.

이 도구는 사용자의 Github 저장소를 바탕으로 해커톤 프로젝트를 추천하는 데 사용됩니다.
다음과 같은 방식으로 진행됩니다:

1. **Github 에이전트** - Github MCP Server를 사용해 저장소와 저장소에 관한 정보를 가져옵니다.
2. **해커톤 에이전트** - Github 에이전트에서 받은 데이터를 바탕으로 사용자의 프로젝트와 사용 언어, AI Agents 해커톤의 프로젝트 트랙을 고려해 창의적인 해커톤 프로젝트 아이디어를 제안합니다.
3. **이벤트 에이전트** - 해커톤 에이전트의 제안을 바탕으로 AI Agent Hackathon 시리즈에서 관련 이벤트를 추천합니다.
## 코드 실행 

### 종속성 설치

이 선택적 Chainlit UI는 Chainlit의 기본 제공 MCP 통합 기능을 사용합니다. Chainlit
2.12.0은 현재 다음을 필요로 합니다 `mcp<2`, 반면 이 과정의 다른 MCP 예제는 다음을 사용합니다
이 데모는 별도의 가상 환경에 설치하세요:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 환경 변수

이 데모는 Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server, Azure AI Search를 사용합니다.

이 도구를 사용하려면 적절한 환경 변수를 설정해야 합니다:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit 서버 실행

MCP 서버에 연결하기 위해 이 데모는 채팅 인터페이스로 Chainlit을 사용합니다. 

서버를 실행하려면 터미널에서 다음 명령을 사용하세요:

```bash
chainlit run app.py -w
```

이 명령을 실행하면 Chainlit 서버가 다음 주소에서 시작되고 `localhost:8000` Azure AI Search 인덱스에 다음 항목도 채워집니다 `event-descriptions.md` 콘텐츠. 

## MCP 서버에 연결

Github MCP Server에 연결하려면 "Type your message here.." 채팅 상자 아래의 "플러그" 아이콘을 선택하세요:

![MCP 연결](../../../../../translated_images/ko/mcp-chainlit-1.7ed66d648e3cfb28.webp)

그런 다음 "Connect an MCP"를 클릭해 Github MCP Server에 연결하는 명령을 추가할 수 있습니다:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]"를 실제 개인용 액세스 토큰으로 바꾸세요. 

연결한 후에는 (1) 플러그 아이콘 옆에 표시되어 연결이 완료되었음을 확인할 수 있습니다. 표시되지 않으면 다음 명령을 사용해 chainlit 서버를 다시 시작해 보세요 `chainlit run app.py -w`.

## 데모 사용 

해커톤 프로젝트를 추천하는 에이전트 워크플로를 시작하려면 다음과 같은 메시지를 입력하면 됩니다: 

"Github 사용자 koreyspace를 위한 해커톤 프로젝트를 추천해 주세요"

Router Agent는 요청을 분석하고 어떤 에이전트 조합이 (GitHub, Hackathon, Events) 사용자의 요청을 처리하기에 가장 적합한지 판단합니다. 에이전트들은 협력하여 GitHub 저장소 분석, 프로젝트 아이디어 구상, 관련 기술 이벤트를 바탕으로 포괄적인 추천을 제공합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->