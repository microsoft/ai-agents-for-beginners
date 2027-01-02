---
name: local-ai-agents
license: MIT
---
# Criar agentes de IA locais com Foundry Local e Qwen

> Competência complementar para [Lição 17 – Criar agentes de IA locais](../../../17-creating-local-ai-agents/README.md).
> Utilize-a para ajudar um formando a criar um agente que raciocina, chama ferramentas e pesquisa
> documentação inteiramente na sua própria máquina — sem inferência na nuvem. Fundamente todas as
> recomendações no conteúdo da lição e no bloco de notas executável.

## Ativação

Ative esta competência quando um formando quiser:
- Executar um agente **inteiramente no dispositivo** por motivos de privacidade, custo ou utilização offline.
- Disponibilizar um modelo localmente com o **Foundry Local** e estabelecer ligação através do ponto final compatível com OpenAI.
- Utilizar um modelo **Qwen com chamada de funções** para permitir chamadas de ferramentas locais fiáveis.
- Adicionar **RAG local** (Chroma) ou um **servidor MCP local**.
- Conceber uma estratégia **híbrida** local//nuvem.

## Modelo mental essencial

Um SLM troca abrangência por privacidade, baixo custo e funcionamento offline. A estratégia vencedora é
a seguinte: **deixar o SLM orquestrar e deixar as ferramentas fazer o trabalho pesado.** O
modelo não precisa de *conhecer* a base de código — precisa de saber quando chamar
`read_file` e `search_docs`. Isso tira partido dos pontos fortes de um SLM: decisões (limitadas
como a seleção de ferramentas) e evita os seus pontos fracos: conhecimento (abrangente e raciocínio longo com várias etapas
.).

## Porque é que estes componentes específicos

- **Foundry Local** disponibiliza um ponto final HTTP **compatível com OpenAI**, para que o código de agentes na nuvem possa ser reutilizado, alterando apenas `base_url` (e utilizando uma chave de API local de substituição). Também seleciona automaticamente a melhor compilação (CPU/GPU/NPU) para a máquina.
- **Qwen** Os modelos são treinados para chamadas de funções e produzem chamadas de ferramentas bem formatadas de forma consistente — é isto que transforma um modelo local de *conversação* num *agente*.
- **Chroma** é executado no processo e armazena vetores em disco, pelo que todo o pipeline RAG (incorporar → armazenar → obter → raciocinar) permanece local.
- **MCP** é um protocolo de transporte, não um serviço na nuvem: um servidor MCP pode ser executado localmente através de `stdio`.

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

~8 GB de RAM é um mínimo realista; uma GPU ou/NPU ajuda, mas não é necessária.

## Padrões-chave a reproduzir

Oriente o formando para o bloco de notas
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Ferramentas isoladas**: cada ferramenta de ficheiros resolve os caminhos e rejeita tudo o que esteja fora de uma única raiz do projeto — mesmo localmente, uma ferramenta é executada com as permissões do utilizador.
- **Ciclo de chamada de ferramentas**: registe as ferramentas com o esquema de ferramentas OpenAI, execute localmente as ferramentas solicitadas, devolva os resultados e repita até obter uma resposta final.
- **RAG local**: adicione documentos a uma coleção Chroma; `search_docs` devolve os fragmentos mais relevantes.
- **MCP local**: ligue-se a um servidor local através de `stdio`; limite o âmbito a um diretório do projeto e valide os resultados.

## Encaminhamento híbrido (local como um dos modelos)

| Situação | Onde é executado |
|-----------|---------------|
| Dados sensíveis / offline | SLM local |
| Tarefa simples e limitada | SLM local (barato e rápido) |
| Raciocínio complexo com várias etapas sobre dados não sensíveis | Modelo na nuvem |
| Indisponibilidade da nuvem | SLM local (degradação gradual) |

Isto reproduz a ideia de encaminhamento entre modelos da Lição 16, com a estação de trabalho como uma
das opções de encaminhamento. Prefira conceções que recorram ao processamento local como alternativa, para que o agente perca
qualidade em vez de falhar por completo.

## Salvaguardas para o assistente

- Mantenha todas as operações das/ferramentas de ficheiros limitadas a um diretório de projeto isolado.
- Não envie código nem dados para a nuvem quando o objetivo declarado pelo formando for a privacidade ou a utilização/offline — mantenha todo o pipeline local.
- Defina expectativas realistas quanto à qualidade dos SLM; privilegie ferramentas e RAG em vez do conhecimento memorizado pelo modelo.
- Tenha em conta que a Lição 17 não tem um ponto final **Foundry Responses** ; por isso, a ação de teste rápido na nuvem não se aplica — valide executando o bloco de notas localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->