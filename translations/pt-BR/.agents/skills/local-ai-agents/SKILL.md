---
name: local-ai-agents
license: MIT
---
# Criando Agentes de IA Locais com Foundry Local e Qwen

> Habilidade complementar para [Lição 17 – Criando Agentes de IA Locais](../../../17-creating-local-ai-agents/README.md).
> Use-a para ajudar um aprendiz a construir um agente que raciocina, chama ferramentas e busca
> documentação inteiramente em sua própria máquina — sem inferência na nuvem. Fundamente toda
> recomendação no conteúdo da lição e no notebook executável.

## Gatilhos

Ative essa habilidade quando um aprendiz quiser:
- Executar um agente **totalmente no dispositivo** por razões de privacidade, custo ou uso off-line.
- Servir um modelo localmente com **Foundry Local** e conectar via o endpoint compatível com OpenAI.
- Usar um modelo de **chamada de função Qwen** para conduzir chamadas de ferramenta locais confiáveis.
- Adicionar **RAG local** (Chroma) ou um **servidor MCP local**.
- Projetar uma estratégia de roteamento **híbrida** local/nuvem.

## Modelo mental central

Um SLM troca amplitude por privacidade, custo e operação off-line. A estratégia vencedora:
**deixe o SLM orquestrar e deixe as ferramentas fazerem o trabalho pesado.** O
modelo não precisa *conhecer* a base de código — ele precisa saber quando chamar
`read_file` e `search_docs`. Isso joga a favor da força do SLM (decisões limitadas
como seleção de ferramentas) e contra sua fraqueza (conhecimento amplo, raciocínio de múltiplos saltos).


## Por que essas peças específicas

- **Foundry Local** expõe um **endpoint HTTP compatível com OpenAI**, então o código do agente na nuvem é transferido mudando apenas `base_url` (e usando uma chave de API local fictícia). Também seleciona automaticamente a melhor build (CPU/GPU/NPU) para a máquina.
- Modelos **Qwen** são treinados para chamada de funções e emitem chamadas de ferramentas bem formadas consistentemente — isso é o que transforma um modelo local de *chat* em um *agente* local.
- **Chroma** roda em processo e armazena vetores no disco, assim toda a pipeline RAG (incorporar → armazenar → recuperar → raciocinar) permanece local.
- **MCP** é um transporte, não um serviço na nuvem: um servidor MCP pode rodar localmente sobre `stdio`.

## Configuração essencial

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

Aponte o aprendiz para o notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Ferramentas isoladas**: cada ferramenta de arquivo resolve caminhos e rejeita qualquer coisa fora de uma única raiz de projeto — mesmo localmente, uma ferramenta roda com permissões do usuário.
- **Loop de chamada de ferramentas**: registre ferramentas com o esquema de ferramentas OpenAI, execute as ferramentas solicitadas localmente, envie os resultados de volta, repita até uma resposta final.
- **RAG local**: insira documentos em uma coleção Chroma; `search_docs` retorna os melhores fragmentos entre os k principais.
- **MCP local**: conecta a um servidor local sobre `stdio`; delimite para um diretório de projeto e valide suas saídas.

## Roteamento híbrido (local como um dos modelos)

| Situação | Onde roda |
|-----------|---------------|
| Dados sensíveis / off-line | SLM Local |
| Tarefa simples, limitada | SLM Local (barato, rápido) |
| Raciocínio complexo de múltiplos saltos sobre dados não sensíveis | Modelo na nuvem |
| Queda da nuvem | SLM Local (degradação suave) |

Isso espelha a ideia de roteamento de modelo da Lição 16, com a estação de trabalho sendo uma das rotas. Prefira designs que voltem para o local para que o agente degrade em
qualidade em vez de falhar totalmente.


## Salvaguardas para o assistente

- Mantenha toda operação de arquivo/ferramenta limitada a um diretório de projeto isolado.
- Não envie código ou dados para a nuvem quando o objetivo declarado do aprendiz for privacidade/off-line — mantenha toda a pipeline local.
- Defina expectativas realistas para a qualidade do SLM; apoie-se em ferramentas e RAG em vez do conhecimento memorizado do modelo.
- Observe que a Lição 17 **não** tem endpoint de Respostas Foundry, então a ação de teste na nuvem não se aplica — valide executando o notebook localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->