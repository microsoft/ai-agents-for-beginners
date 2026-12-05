---
name: local-ai-agents
license: MIT
---
# Criar Agentes de IA Locais com Foundry Local e Qwen

> Competência complementar para [Lição 17 – Criar Agentes de IA Locais](../../../17-creating-local-ai-agents/README.md).
> Use-a para ajudar um aluno a construir um agente que raciocina, chama ferramentas e pesquisa
> documentação totalmente na sua própria máquina — sem inferência na cloud. Baseie todas as
> recomendações no conteúdo da lição e no caderno executável.

## Gatilhos

Ative esta competência quando um aluno quiser:
- Executar um agente **totalmente localmente** por motivos de privacidade, custo ou offline.
- Servir um modelo localmente com **Foundry Local** e conectar via o endpoint compatível com OpenAI.
- Usar um modelo **Qwen de chamada de função** para conduzir chamadas a ferramentas locais de forma fiável.
- Adicionar **RAG local** (Chroma) ou um **servidor MCP local**.
- Projetar uma estratégia de encaminhamento **híbrida** local/cloud.

## Modelo mental central

Um SLM troca abrangência por privacidade, custo e operação offline. A estratégia vencedora:
**deixe o SLM orquestrar e deixe as ferramentas fazerem o trabalho pesado.** O
modelo não precisa de *conhecer* a base do código — precisa de saber quando chamar
`read_file` e `search_docs`. Isso aproveita a força de um SLM (decisões limitadas
como seleção de ferramentas) e evita a sua fraqueza (conhecimento amplo, raciocínio multi-salto longo).


## Porquê estas peças específicas

- **Foundry Local** expõe um **endpoint HTTP compatível com OpenAI**, por isso o código do agente na cloud transfere-se mudando apenas `base_url` (e usando uma chave API local de substituição). Também seleciona automaticamente a melhor build (CPU/GPU/NPU) para a máquina.
- Os modelos **Qwen** são treinados para chamada de funções e emitem chamadas de ferramentas bem formadas de forma consistente — isto é o que transforma um modelo de *chat* local num *agente* local.
- O **Chroma** corre em processo e armazena vetores no disco, por isso toda a pipeline de RAG (embed → armazenar → recuperar → raciocinar) mantém-se local.
- O **MCP** é um transporte, não um serviço cloud: um servidor MCP pode correr localmente sobre `stdio`.

## Essenciais de configuração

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

~8 GB RAM é um mínimo realista; uma GPU/NPU ajuda mas não é obrigatória.

## Padrões chave para reproduzir

Indique ao aluno o caderno
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Ferramentas sandboxed**: cada ferramenta de ficheiro resolve caminhos e rejeita tudo fora de uma única raiz de projeto — mesmo localmente, uma ferramenta corre com permissões do utilizador.
- **Loop de chamada de ferramentas**: registar ferramentas com o esquema OpenAI, executar localmente as ferramentas solicitadas, alimentar os resultados de volta, repetir até obter uma resposta final.
- **RAG local**: inserir documentos numa coleção Chroma; `search_docs` retorna os top-k pedaços.
- **MCP local**: conectar a um servidor local sobre `stdio`; limitar a um diretório de projeto e validar os seus outputs.

## Encaminhamento híbrido (local como um dos modelos)

| Situação | Onde corre |
|-----------|---------------|
| Dados sensíveis / offline | SLM local |
| Tarefa simples e limitada | SLM local (barato, rápido) |
| Raciocínio multi-salto difícil em dados não sensíveis | Modelo cloud |
| Falha na cloud | SLM local (degradação suave) |

Isto espelha a ideia de encaminhamento por modelo da Lição 16, com a estação de trabalho como uma
das rotas. Prefira designs que recorram ao local para que o agente degrade em
qualidade em vez de falhar completamente.

## Guardrails para o assistente

- Mantenha todas as operações de ficheiro/ferramenta limitadas a um diretório de projeto sandboxed.
- Não envie código ou dados para a cloud quando o objetivo declarado do aluno for privacidade/offline — mantenha toda a pipeline local.
- Defina expectativas realistas para a qualidade do SLM; apoie-se em ferramentas e RAG em vez do conhecimento memorizado do modelo.
- Note que a Lição 17 **não** tem endpoint Foundry Responses, logo a ação de teste rápido na cloud não se aplica — valide executando o caderno localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->