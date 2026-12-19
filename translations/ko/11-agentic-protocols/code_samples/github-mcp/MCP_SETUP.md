# MCP 서버 통합 가이드

## 사전 요구 사항
- Node.js 설치 (버전 14 이상)
- npm 패키지 관리자
- 필수 종속 항목이 설치된 Python 환경

## 설정 단계

1. **MCP 서버 패키지 설치**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCP 서버 시작**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   서버가 시작되고 연결 URL이 표시되어야 합니다.

3. **연결 확인**
   - 플러그 아이콘을 찾으세요 (🔌) Chainlit 인터페이스에서
   - 숫자 하나가 (1) 플러그 아이콘 옆에 표시되면 연결에 성공한 것입니다
   - 콘솔에 다음이 표시되어야 합니다: "GitHub plugin setup completed successfully" (추가 상태 메시지도 함께 표시됩니다)

## 문제 해결

### 일반적인 문제

1. **포트 충돌**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   해결 방법: 다음을 사용해 포트를 변경하세요:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **인증 문제**
   - GitHub 자격 증명이 올바르게 구성되었는지 확인하세요
   - .env 파일에 필수 토큰이 포함되어 있는지 확인하세요
   - GitHub API에 액세스할 수 있는지 확인하세요

3. **연결 실패**
   - 서버가 예상한 포트에서 실행 중인지 확인하세요
   - 방화벽 설정을 확인하세요
   - Python 환경에 필요한 패키지가 설치되어 있는지 확인하세요

## 연결 확인

다음과 같은 경우 MCP 서버가 제대로 연결된 것입니다:
1. 콘솔에 "GitHub plugin setup completed successfully"가 표시됨
2. 연결 로그에 "✓ MCP Connection Status: Active"가 표시됨
3. 채팅 인터페이스에서 GitHub 명령이 작동함

## 환경 변수

.env 파일에 다음 항목이 필요합니다:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## 연결 테스트

채팅에서 다음 테스트 메시지를 보내세요:
```
Show me the repositories for username: [GitHub Username]
```
성공적으로 응답하면 저장소 정보가 표시됩니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->