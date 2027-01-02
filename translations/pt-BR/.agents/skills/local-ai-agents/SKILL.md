---
name: local-ai-agents
license: MIT
---
# Criando agentes de IA locais com Foundry Local e Qwen

> Skill complementar para [Lição 17 – Criando agentes de IA locais](../../../17-creating-local-ai-agents/README.md).
> Use-a para ajudar um aluno a criar um agente que raciocina, chama ferramentas e pesquisa
> a documentação inteiramente na própria máquina — sem inferência na nuvem. Fundamente cada
> recomendação no conteúdo da lição e no notebook executável.

## Gatilhos

Ative esta skill quando um aluno quiser:
- Executar um agente **totalmente no dispositivo** por motivos de privacidade, custo ou para uso offline.
- Executar um modelo localmente com **Foundry Local** e conectá-lo pelo endpoint compatível com OpenAI.
- Usar um modelo de **chamada de funções Qwen** para realizar chamadas de ferramentas locais confiáveis.
- Adicionar **RAG local** (Chroma) ou um **servidor MCP local**.
- Criar uma estratégia de roteamento **híbrida** local/e na nuvem.

## Modelo mental central

Um SLM troca amplitude por privacidade, baixo custo e operação offline. A melhor
estratégia: **deixe o SLM orquestrar e deixe as ferramentas fazerem o trabalho pesado.** O
modelo não precisa *conhecer* a base de código — precisa saber quando chamar
`read_file` e `search_docs`. Isso favorece os pontos fortes de um SLM (decisões delimitadas
como a seleção de ferramentas) e evita seus pontos fracos (conhecimento amplo, raciocínio longo com várias etapas
e encadeamentos).

## Por que esses componentes específicos

- **Foundry Local** expõe um endpoint HTTP **compatível com OpenAI**, para que o código do agente na nuvem possa ser reaproveitado alterando apenas `base_url` (e usando uma chave de API local fictícia). Ele também seleciona automaticamente a melhor compilação (de CPU/GPU/NPU) para a máquina.
- **Qwen** Os modelos são treinados para chamadas de funções e emitem chamadas de ferramentas bem formatadas de maneira consistente — é isso que transforma um modelo local de *chat* em um agente local de *IA*.
- **Chroma** é executado no processo e armazena vetores no disco, mantendo todo o pipeline de RAG (incorporar → armazenar → recuperar → raciocinar) local.
- **MCP** é um protocolo de transporte, não um serviço de nuvem: um servidor MCP pode ser executado localmente por `stdio`.

## Elementos essenciais da configuração

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB de RAM são um mínimo realista; uma GPU/ou NPU ajuda, mas não é necessária.

## Padrões importantes a reproduzir

Oriente o aluno a consultar o notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Ferramentas em sandbox**: toda ferramenta de arquivo resolve os caminhos e rejeita qualquer caminho fora de uma única raiz do projeto — mesmo localmente, uma ferramenta é executada com as permissões do usuário.
- **Loop de chamada de ferramentas**: registre ferramentas com o esquema de ferramentas da OpenAI, execute localmente as ferramentas solicitadas, envie os resultados de volta e repita até obter uma resposta final.
- **RAG local**: insira documentos em uma coleção do Chroma; `search_docs` retorna os trechos mais relevantes.
- **MCP local**: conecte-se a um servidor local por `stdio`; limite o escopo a um diretório do projeto e valide as saídas.

## Roteamento híbrido (com um modelo local entre as opções)

| Situação | Onde é executado |
|-----------|---------------|
| Dados sensíveis / offline | SLM local |
| Tarefa simples e delimitada | SLM local (barato e rápido) |
| Raciocínio difícil com várias etapas sobre dados não sensíveis | Modelo na nuvem |
| Indisponibilidade da nuvem | SLM local (degradação gradual) |

Isso reflete a ideia de roteamento de modelos da Lição 16, com a estação de trabalho como uma
das rotas. Prefira projetos que recorram ao ambiente local, para que o agente tenha uma queda de
qualidade em vez de falhar completamente.

## Proteções para o assistente

- Mantenha cada operação de/ferramenta de arquivo restrita a um diretório de projeto em sandbox.
- Não envie código ou dados para a nuvem quando o objetivo declarado pelo aluno for privacidade/ou uso offline — mantenha todo o pipeline local.
- Defina expectativas realistas para a qualidade dos SLMs; use ferramentas e RAG em vez de depender do conhecimento memorizado pelo modelo.
- Observe que a Lição 17 não tem um endpoint **Foundry Responses** , portanto a ação de teste rápido na nuvem não se aplica — valide executando o notebook localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->