[![Design Multiagente](../../../translated_images/pt-BR/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_
# Metacognição em agentes de IA

## Introdução

O [notebook do Python](./code_samples/09-python-agent-framework.ipynb) é executado em um projeto do Foundry usando seu login da CLI. Siga a [configuração do curso](../00-course-setup/README.md#verify-your-setup); a chave de API mostrada em um exemplo separado abaixo não é necessária para o notebook.

Boas-vindas à aula sobre metacognição em agentes de IA! Este capítulo foi criado para iniciantes curiosos sobre como os agentes de IA podem refletir sobre seus próprios processos de pensamento. Ao final desta aula, você entenderá conceitos fundamentais e terá exemplos práticos para aplicar a metacognição no design de agentes de IA.

## Objetivos de aprendizagem

Após concluir esta aula, você será capaz de:

1. Entender as implicações dos ciclos de raciocínio nas definições de agentes.
2. Usar técnicas de planejamento e avaliação para ajudar agentes a se autocorrigirem.
3. Criar seus próprios agentes capazes de manipular código para realizar tarefas.

## Introdução à metacognição

Metacognição refere-se a processos cognitivos de ordem superior que envolvem pensar sobre o próprio pensamento. Para agentes de IA, isso significa ser capaz de avaliar e ajustar suas ações com base na autoconsciência e em experiências anteriores. A metacognição, ou "pensar sobre o pensamento", é um conceito importante no desenvolvimento de sistemas de IA agêntica. Ela envolve sistemas de IA conscientes de seus próprios processos internos e capazes de monitorar, regular e adaptar seu comportamento de acordo com isso. É algo muito parecido com o que fazemos quando percebemos o clima de uma situação ou analisamos um problema. Essa autoconsciência pode ajudar sistemas de IA a tomar decisões melhores, identificar erros e melhorar seu desempenho ao longo do tempo — relacionando-se novamente com o teste de Turing e o debate sobre se a IA vai dominar tudo.

No contexto de sistemas de IA agêntica, a metacognição pode ajudar a enfrentar vários desafios, como:
- Transparência: Garantir que os sistemas de IA consigam explicar seu raciocínio e suas decisões.
- Raciocínio: Aprimorar a capacidade dos sistemas de IA de sintetizar informações e tomar decisões acertadas.
- Adaptação: Permitir que os sistemas de IA se ajustem a novos ambientes e a condições em constante mudança.
- Percepção: Melhorar a precisão dos sistemas de IA ao reconhecer e interpretar dados do ambiente.

### O que é metacognição?

Metacognição, ou "pensar sobre o pensamento", é um processo cognitivo de ordem superior que envolve autoconsciência e autorregulação dos próprios processos cognitivos. No campo da IA, a metacognição capacita agentes a avaliar e adaptar suas estratégias e ações, levando a melhores capacidades de resolução de problemas e tomada de decisões. Ao compreender a metacognição, você pode projetar agentes de IA que não são apenas mais inteligentes, mas também mais adaptáveis e eficientes. Na verdadeira metacognição, você veria a IA raciocinando explicitamente sobre o próprio raciocínio.

Exemplo: “Priorizei os voos mais baratos porque… talvez eu esteja deixando de considerar voos diretos; vou verificar novamente.”.
Acompanhar como ou por que escolheu uma determinada rota.
- Perceber que cometeu erros por depender demais das preferências do usuário da última vez e, por isso, modificar sua estratégia de tomada de decisões, não apenas a recomendação final.
- Diagnosticar padrões como: “Sempre que vejo o usuário mencionar ‘lotado demais’, não devo apenas remover certas atrações, mas também refletir que meu método de escolher as ‘principais atrações’ é falho se eu sempre as classifico por popularidade.”

### Importância da metacognição em agentes de IA

A metacognição desempenha um papel crucial no design de agentes de IA por vários motivos:

![Importância da metacognição](../../../translated_images/pt-BR/importance-of-metacognition.b381afe9aae352f7.webp)

- Autorreflexão: Os agentes podem avaliar o próprio desempenho e identificar áreas que precisam de melhorias.
- Adaptabilidade: Os agentes podem modificar suas estratégias com base em experiências anteriores e em ambientes em transformação.
- Correção de erros: Os agentes podem detectar e corrigir erros de forma autônoma, levando a resultados mais precisos.
- Gerenciamento de recursos: Os agentes podem otimizar o uso de recursos, como tempo e poder computacional, planejando e avaliando suas ações.

## Componentes de um agente de IA

Antes de nos aprofundarmos nos processos metacognitivos, é essencial entender os componentes básicos de um agente de IA. Um agente de IA geralmente é composto por:

- Persona: A personalidade e as características do agente, que definem como ele interage com os usuários.
- Ferramentas: Os recursos e as funções que o agente pode executar.
- Habilidades: O conhecimento e a experiência que o agente possui.

Esses componentes trabalham em conjunto para criar uma "unidade de especialização" capaz de realizar tarefas específicas.

**Exemplo**:
Considere um agente de viagens, um serviço de agente que não apenas planeja suas férias, mas também ajusta sua rota com base em dados em tempo real e em experiências anteriores de viagens de clientes.

### Exemplo: metacognição em um serviço de agente de viagens

Imagine que você está projetando um serviço de agente de viagens com tecnologia de IA. Esse agente, "Travel Agent", ajuda os usuários a planejar as férias. Para incorporar a metacognição, o Travel Agent precisa avaliar e ajustar suas ações com base na autoconsciência e em experiências anteriores. Veja como a metacognição poderia atuar:

#### Tarefa atual

A tarefa atual é ajudar um usuário a planejar uma viagem a Paris.

#### Etapas para concluir a tarefa

1. **Coletar as preferências do usuário**: Pergunte ao usuário sobre as datas da viagem, o orçamento, os interesses (por exemplo, museus, gastronomia, compras) e quaisquer requisitos específicos.
2. **Recuperar informações**: Pesquise opções de voos, acomodações, atrações e restaurantes que correspondam às preferências do usuário.
3. **Gerar recomendações**: Forneça um itinerário personalizado com detalhes dos voos, reservas de hotel e atividades sugeridas.
4. **Ajustar com base no feedback**: Peça ao usuário que dê feedback sobre as recomendações e faça os ajustes necessários.

#### Recursos necessários

- Acesso a bancos de dados de reservas de voos e hotéis.
- Informações sobre atrações e restaurantes de Paris.
- Dados de feedback dos usuários de interações anteriores.

#### Experiência e autorreflexão

O Travel Agent usa metacognição para avaliar seu desempenho e aprender com experiências anteriores. Por exemplo:

1. **Analisar o feedback do usuário**: O Travel Agent analisa o feedback dos usuários para determinar quais recomendações foram bem recebidas e quais não foram. Ele ajusta as sugestões futuras de acordo com isso.
2. **Adaptabilidade**: Se um usuário já mencionou que não gosta de lugares lotados, o Travel Agent evitará recomendar locais turísticos populares nos horários de pico no futuro.
3. **Correção de erros**: Se o Travel Agent cometeu um erro em uma reserva anterior, como sugerir um hotel sem vagas, ele aprende a verificar a disponibilidade com mais rigor antes de fazer recomendações.

#### Exemplo prático para desenvolvedores

Veja um exemplo simplificado de como poderia ser o código do Travel Agent ao incorporar a metacognição:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Por que a metacognição é importante

- **Autorreflexão**: Os agentes podem analisar seu desempenho e identificar áreas que precisam de melhorias.
- **Adaptabilidade**: Os agentes podem modificar estratégias com base no feedback e em condições em transformação.
- **Correção de erros**: Os agentes podem detectar e corrigir erros de forma autônoma.
- **Gerenciamento de recursos**: Os agentes podem otimizar o uso de recursos, como tempo e poder computacional.

Ao incorporar a metacognição, o Travel Agent pode fornecer recomendações de viagem mais personalizadas e precisas, melhorando a experiência geral do usuário.

---

## 2. Planejamento em agentes

O planejamento é um componente essencial do comportamento de agentes de IA. Ele envolve delinear as etapas necessárias para atingir um objetivo, considerando o estado atual, os recursos e os possíveis obstáculos.

### Elementos do planejamento

- **Tarefa atual**: Definir claramente a tarefa.
- **Etapas para concluir a tarefa**: Dividir a tarefa em etapas gerenciáveis.
- **Recursos necessários**: Identificar os recursos necessários.
- **Experiência**: Usar experiências anteriores para orientar o planejamento.

**Exemplo**:
Veja a seguir as etapas que o Travel Agent precisa seguir para ajudar um usuário a planejar sua viagem com eficiência:

### Etapas para o Travel Agent

1. **Coletar as preferências do usuário**
   - Pergunte ao usuário detalhes sobre as datas da viagem, o orçamento, os interesses e quaisquer requisitos específicos.
   - Exemplos: "Quando você pretende viajar?" "Qual é a faixa do seu orçamento?" "Quais atividades você gosta de fazer nas férias?"

2. **Recuperar informações**
   - Pesquise opções de viagem relevantes com base nas preferências do usuário.
   - **Voos**: Procure voos disponíveis dentro do orçamento do usuário e nas datas de viagem de sua preferência.
   - **Acomodações**: Encontre hotéis ou imóveis para alugar que correspondam às preferências do usuário quanto à localização, ao preço e às comodidades.
   - **Atrações e restaurantes**: Identifique atrações populares, atividades e opções de restaurantes que correspondam aos interesses do usuário.

3. **Gerar recomendações**
   - Reúna as informações recuperadas em um itinerário personalizado.
   - Forneça detalhes como opções de voos, reservas de hotel e atividades sugeridas, adaptando as recomendações às preferências do usuário.

4. **Apresentar o itinerário ao usuário**
   - Compartilhe o itinerário proposto com o usuário para que ele o avalie.
   - Exemplo: "Aqui está uma sugestão de itinerário para sua viagem a Paris. Ele inclui detalhes dos voos, reservas de hotel e uma lista de atividades e restaurantes recomendados. Conte-me o que achou!"

5. **Coletar feedback**
   - Peça ao usuário que dê feedback sobre o itinerário proposto.
   - Exemplos: "Você gostou das opções de voo?" "O hotel atende às suas necessidades?" "Há alguma atividade que gostaria de adicionar ou remover?"

6. **Ajustar com base no feedback**
   - Modifique o itinerário com base no feedback do usuário.
   - Faça as alterações necessárias nas recomendações de voos, acomodações e atividades para que correspondam melhor às preferências do usuário.

7. **Confirmação final**
   - Apresente o itinerário atualizado ao usuário para confirmação final.
   - Exemplo: "Fiz os ajustes com base no seu feedback. Aqui está o itinerário atualizado. Está tudo certo para você?"

8. **Reservar e confirmar**
   - Assim que o usuário aprovar o itinerário, prossiga com a reserva de voos, acomodações e quaisquer atividades planejadas com antecedência.
   - Envie os detalhes da confirmação ao usuário.

9. **Oferecer suporte contínuo**
   - Permaneça disponível para ajudar o usuário com alterações ou solicitações adicionais antes e durante a viagem.
   - Exemplo: "Se precisar de mais alguma ajuda durante sua viagem, fique à vontade para falar comigo a qualquer momento!"

### Exemplo de interação

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Sistema RAG corretivo

Primeiro, vamos começar entendendo a diferença entre a ferramenta RAG e o carregamento antecipado de contexto

![RAG versus carregamento de contexto](../../../translated_images/pt-BR/rag-vs-context.9eae588520c00921.webp)

### Geração aumentada por recuperação (RAG)

O RAG combina um sistema de recuperação com um modelo generativo. Quando uma consulta é feita, o sistema de recuperação busca documentos ou dados relevantes em uma fonte externa, e essas informações recuperadas são usadas para complementar a entrada do modelo generativo. Isso ajuda o modelo a gerar respostas mais precisas e contextualmente relevantes.

Em um sistema RAG, o agente recupera informações relevantes de uma base de conhecimento e as usa para gerar respostas ou ações apropriadas.

### Abordagem RAG corretiva

A abordagem RAG corretiva concentra-se no uso de técnicas RAG para corrigir erros e melhorar a precisão dos agentes de IA. Isso envolve:

1. **Técnica de prompting**: Usar prompts específicos para orientar o agente na recuperação de informações relevantes.
2. **Ferramenta**: Implementar algoritmos e mecanismos que permitam ao agente avaliar a relevância das informações recuperadas e gerar respostas precisas.
3. **Avaliação**: Avaliar continuamente o desempenho do agente e fazer ajustes para melhorar sua precisão e eficiência.

#### Exemplo: RAG corretivo em um agente de pesquisa

Considere um agente de pesquisa que recupera informações da web para responder a consultas dos usuários. A abordagem RAG corretiva poderia envolver:

1. **Técnica de prompting**: Formular consultas de pesquisa com base na entrada do usuário.
2. **Ferramenta**: Usar processamento de linguagem natural e algoritmos de aprendizado de máquina para classificar e filtrar resultados de pesquisa.
3. **Avaliação**: Analisar o feedback do usuário para identificar e corrigir imprecisões nas informações recuperadas.

### RAG corretivo no Travel Agent

O RAG corretivo (Geração aumentada por recuperação) aprimora a capacidade de uma IA de recuperar e gerar informações enquanto corrige eventuais imprecisões. Vamos ver como o Travel Agent pode usar a abordagem RAG corretiva para fornecer recomendações de viagem mais precisas e relevantes.

Isso envolve:

- **Técnica de prompting:** Usar prompts específicos para orientar o agente na recuperação de informações relevantes.
- **Ferramenta:** Implementar algoritmos e mecanismos que permitam ao agente avaliar a relevância das informações recuperadas e gerar respostas precisas.
- **Avaliação:** Avaliar continuamente o desempenho do agente e fazer ajustes para melhorar sua precisão e eficiência.

#### Etapas para implementar o RAG corretivo no Travel Agent

1. **Interação inicial com o usuário**
   - O Travel Agent coleta as preferências iniciais do usuário, como destino, datas da viagem, orçamento e interesses.
   - Exemplo:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Recuperação de informações**
   - O Travel Agent recupera informações sobre voos, acomodações, atrações e restaurantes com base nas preferências do usuário.
   - Exemplo:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Geração de recomendações iniciais**
   - O Travel Agent usa as informações recuperadas para gerar um itinerário personalizado.
   - Exemplo:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Coleta de feedback do usuário**
   - O Travel Agent pede ao usuário que dê feedback sobre as recomendações iniciais.
   - Exemplo:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Processo RAG corretivo**
   - **Técnica de prompting**: O Travel Agent formula novas consultas de pesquisa com base no feedback do usuário.
     - Exemplo:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Ferramenta**: O Travel Agent usa algoritmos para classificar e filtrar novos resultados de pesquisa, enfatizando a relevância com base no feedback do usuário.
     - Exemplo:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Avaliação**: O Travel Agent avalia continuamente a relevância e a precisão de suas recomendações, analisando o feedback do usuário e fazendo os ajustes necessários.
     - Exemplo:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Exemplo prático

Veja um exemplo simplificado de código Python que incorpora a abordagem RAG corretiva no Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Carregamento Antecipado de Contexto

O carregamento antecipado de contexto envolve carregar contexto ou informações de apoio relevantes no modelo antes de processar uma consulta. Isso significa que o modelo tem acesso a essas informações desde o início, o que pode ajudá-lo a gerar respostas mais informadas sem precisar recuperar dados adicionais durante o processo.

Veja um exemplo simplificado de como poderia ser um carregamento antecipado de contexto para um aplicativo de agente de viagens em Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Explicação

1. **Inicialização (método `__init__`)**: A classe `TravelAgent` pré-carrega um dicionário contendo informações sobre destinos populares, como Paris, Tóquio, Nova York e Sydney. Esse dicionário inclui detalhes como o país, a moeda, o idioma e as principais atrações de cada destino.

2. **Recuperação de informações (método `get_destination_info`)**: Quando um usuário faz uma consulta sobre um destino específico, o método `get_destination_info` busca as informações relevantes no dicionário de contexto pré-carregado.

Ao pré-carregar o contexto, o aplicativo de agente de viagens pode responder rapidamente às consultas dos usuários sem precisar recuperar essas informações de uma fonte externa em tempo real. Isso torna o aplicativo mais eficiente e ágil.

### Inicialização do Plano com uma Meta Antes de Iterar

Inicializar um plano com uma meta envolve começar com um objetivo claro ou um resultado desejado em mente. Ao definir essa meta de antemão, o modelo pode usá-la como princípio orientador ao longo do processo iterativo. Isso ajuda a garantir que cada iteração se aproxime da obtenção do resultado desejado, tornando o processo mais eficiente e focado.

Veja um exemplo de como inicializar um plano de viagem com uma meta antes de iterar para um agente de viagens em Python:

### Cenário

Um agente de viagens quer planejar férias personalizadas para um cliente. A meta é criar um itinerário de viagem que maximize a satisfação do cliente com base em suas preferências e orçamento.

### Etapas

1. Definir as preferências e o orçamento do cliente.
2. Inicializar o plano inicial com base nessas preferências.
3. Iterar para refinar o plano, otimizando-o para a satisfação do cliente.

#### Código Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Explicação do código

1. **Inicialização (método `__init__`)**: A classe `TravelAgent` é inicializada com uma lista de destinos possíveis, cada um com atributos como nome, custo e tipo de atividade.

2. **Inicialização do plano (método `bootstrap_plan`)**: Esse método cria um plano de viagem inicial com base nas preferências e no orçamento do cliente. Ele percorre a lista de destinos e os adiciona ao plano se corresponderem às preferências do cliente e couberem no orçamento.

3. **Correspondência com as preferências (método `match_preferences`)**: Esse método verifica se um destino corresponde às preferências do cliente.

4. **Iteração do plano (método `iterate_plan`)**: Esse método refina o plano inicial tentando substituir cada destino do plano por uma opção mais adequada, considerando as preferências e as restrições orçamentárias do cliente.

5. **Cálculo do custo (método `calculate_cost`)**: Esse método calcula o custo total do plano atual, incluindo um possível novo destino.

#### Exemplo de uso

- **Plano inicial**: O agente de viagens cria um plano inicial com base nas preferências do cliente por passeios turísticos e em um orçamento de $2000.
- **Plano refinado**: O agente de viagens itera o plano, otimizando-o de acordo com as preferências e o orçamento do cliente.

Ao inicializar o plano com uma meta clara (por exemplo, maximizar a satisfação do cliente) e iterar para refiná-lo, o agente de viagens pode criar um itinerário personalizado e otimizado para o cliente. Essa abordagem garante que o plano de viagem esteja alinhado às preferências e ao orçamento do cliente desde o início e melhore a cada iteração.

### Aproveitando o LLM para Reclassificação e Pontuação

Os Modelos de Linguagem de Grande Escala (LLMs) podem ser usados para reclassificação e pontuação, avaliando a relevância e a qualidade dos documentos recuperados ou das respostas geradas. Veja como funciona:

**Recuperação:** A etapa inicial de recuperação busca um conjunto de documentos ou respostas candidatos com base na consulta.

**Reclassificação:** O LLM avalia esses candidatos e os reclassifica com base em sua relevância e qualidade. Essa etapa garante que as informações mais relevantes e de alta qualidade sejam apresentadas primeiro.

**Pontuação:** O LLM atribui pontuações a cada candidato, refletindo sua relevância e qualidade. Isso ajuda a selecionar a melhor resposta ou documento para o usuário.

Ao aproveitar os LLMs para reclassificação e pontuação, o sistema pode fornecer informações mais precisas e relevantes em termos de contexto, melhorando a experiência geral do usuário.

Veja um exemplo de como um agente de viagens poderia usar um Modelo de Linguagem de Grande Escala (LLM) para reclassificar e pontuar destinos de viagem com base nas preferências do usuário em Python:

#### Cenário — Viagem com base nas preferências

Um agente de viagens quer recomendar os melhores destinos de viagem a um cliente com base em suas preferências. O LLM ajudará a reclassificar e pontuar os destinos para garantir que as opções mais relevantes sejam apresentadas.

#### Etapas:

1. Coletar as preferências do usuário.
2. Recuperar uma lista de destinos de viagem possíveis.
3. Usar o LLM para reclassificar e pontuar os destinos com base nas preferências do usuário.

Veja como atualizar o exemplo anterior para usar os Serviços do Azure OpenAI:

#### Requisitos

1. Você precisa ter uma assinatura do Azure.
2. Crie um recurso do Azure OpenAI e obtenha sua chave de API.

#### Exemplo de código Python

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Explicação do código — Agendador de Preferências

1. **Inicialização**: A classe `TravelAgent` é inicializada com uma lista de destinos de viagem possíveis, cada um com atributos como nome e descrição.

2. **Obtenção de recomendações (método `get_recommendations`)**: Esse método gera um prompt para o serviço Azure OpenAI com base nas preferências do usuário e faz uma solicitação HTTP POST à API do Azure OpenAI para obter destinos reclassificados e pontuados.

3. **Geração do prompt (método `generate_prompt`)**: Esse método constrói um prompt para o Azure OpenAI, incluindo as preferências do usuário e a lista de destinos. O prompt orienta o modelo a reclassificar e pontuar os destinos com base nas preferências fornecidas.

4. **Chamada à API**: A biblioteca `requests` é usada para fazer uma solicitação HTTP POST ao endpoint da API do Azure OpenAI. A resposta contém os destinos reclassificados e pontuados.

5. **Exemplo de uso**: O agente de viagens coleta as preferências do usuário (por exemplo, interesse em passeios turísticos e cultura diversificada) e usa o serviço Azure OpenAI para obter recomendações de destinos de viagem reclassificadas e pontuadas.

Não se esqueça de substituir `your_azure_openai_api_key` pela sua chave de API real do Azure OpenAI e `https://your-endpoint.com/...` pela URL real do endpoint da sua implantação do Azure OpenAI.

Ao aproveitar o LLM para reclassificação e pontuação, o agente de viagens pode fornecer recomendações de viagem mais personalizadas e relevantes aos clientes, aprimorando sua experiência geral.

### RAG: Técnica de Prompting versus Ferramenta

A geração aumentada por recuperação (RAG) pode ser tanto uma técnica de prompting quanto uma ferramenta no desenvolvimento de agentes de IA. Entender a diferença entre as duas pode ajudar você a aproveitar o RAG com mais eficácia em seus projetos.

#### RAG como técnica de prompting

**O que é?**

- Como técnica de prompting, o RAG envolve a formulação de consultas ou prompts específicos para orientar a recuperação de informações relevantes de um grande corpus ou banco de dados. Essas informações são então usadas para gerar respostas ou ações.

**Como funciona:**

1. **Formular prompts**: Crie prompts ou consultas bem estruturados com base na tarefa em questão ou na entrada do usuário.
2. **Recuperar informações**: Use os prompts para buscar dados relevantes em uma base de conhecimento ou conjunto de dados preexistente.
3. **Gerar resposta**: Combine as informações recuperadas com modelos de IA generativa para produzir uma resposta abrangente e coerente.

**Exemplo em um agente de viagens**:

- Entrada do usuário: "Quero visitar museus em Paris."
- Prompt: "Encontre os principais museus de Paris."
- Informações recuperadas: Detalhes sobre o Museu do Louvre, o Musée d'Orsay etc.
- Resposta gerada: "Aqui estão alguns dos principais museus de Paris: Museu do Louvre, Musée d'Orsay e Centre Pompidou."

#### RAG como ferramenta

**O que é?**

- Como ferramenta, o RAG é um sistema integrado que automatiza o processo de recuperação e geração, facilitando a implementação de funcionalidades complexas de IA pelos desenvolvedores sem que precisem criar prompts manualmente para cada consulta.

**Como funciona:**

1. **Integração**: Incorpore o RAG à arquitetura do agente de IA, permitindo que ele lide automaticamente com as tarefas de recuperação e geração.
2. **Automação**: A ferramenta gerencia todo o processo, desde o recebimento da entrada do usuário até a geração da resposta final, sem exigir prompts explícitos para cada etapa.
3. **Eficiência**: Aumenta o desempenho do agente ao simplificar o processo de recuperação e geração, permitindo respostas mais rápidas e precisas.

**Exemplo em um agente de viagens**:

- Entrada do usuário: "Quero visitar museus em Paris."
- Ferramenta RAG: Recupera automaticamente informações sobre museus e gera uma resposta.
- Resposta gerada: "Aqui estão alguns dos principais museus de Paris: Museu do Louvre, Musée d'Orsay e Centre Pompidou."

### Comparação

| Aspecto                | Técnica de prompting                                       | Ferramenta                                             |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual vs. automático**| Formulação manual de prompts para cada consulta.             | Processo automatizado de recuperação e geração.       |
| **Controle**            | Oferece mais controle sobre o processo de recuperação.       | Simplifica e automatiza a recuperação e a geração.|
| **Flexibilidade**       | Permite prompts personalizados para necessidades específicas.| Mais eficiente em implementações de grande escala.       |
| **Complexidade**        | Exige a criação e o ajuste de prompts.                       | Mais fácil de integrar à arquitetura de um agente de IA. |

### Exemplos práticos

**Exemplo de técnica de prompting:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Exemplo de ferramenta:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Avaliação da relevância

Avaliar a relevância é um aspecto crucial do desempenho de agentes de IA. Isso garante que as informações recuperadas e geradas pelo agente sejam apropriadas, precisas e úteis para o usuário. Vamos explorar como avaliar a relevância em agentes de IA, incluindo exemplos práticos e técnicas.

#### Conceitos-chave na avaliação da relevância

1. **Consciência do contexto**:
   - O agente precisa entender o contexto da consulta do usuário para recuperar e gerar informações relevantes.
   - Exemplo: Se um usuário pedir os "melhores restaurantes de Paris", o agente deve considerar as preferências do usuário, como tipo de culinária e orçamento.

2. **Precisão**:
   - As informações fornecidas pelo agente devem ser factualmente corretas e atualizadas.
   - Exemplo: Recomendar restaurantes que estejam abertos atualmente e tenham boas avaliações, em vez de opções desatualizadas ou fechadas.

3. **Intenção do usuário**:
   - O agente deve inferir a intenção do usuário por trás da consulta para fornecer as informações mais relevantes.
   - Exemplo: Se um usuário pedir "hotéis econômicos", o agente deve priorizar opções acessíveis.

4. **Ciclo de feedback**:
   - Coletar e analisar continuamente o feedback dos usuários ajuda o agente a aprimorar seu processo de avaliação de relevância.
   - Exemplo: Incorporar as avaliações e o feedback dos usuários sobre recomendações anteriores para melhorar respostas futuras.

#### Técnicas práticas para avaliar a relevância

1. **Pontuação de relevância**:
   - Atribua uma pontuação de relevância a cada item recuperado com base no quanto ele corresponde à consulta e às preferências do usuário.
   - Exemplo:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtragem e classificação**:
   - Filtre os itens irrelevantes e classifique os restantes com base nas pontuações de relevância.
   - Exemplo:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Processamento de Linguagem Natural (PLN)**:
   - Use técnicas de PLN para entender a consulta do usuário e recuperar informações relevantes.
   - Exemplo:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integração do feedback do usuário**:
   - Colete o feedback dos usuários sobre as recomendações fornecidas e use-o para ajustar futuras avaliações de relevância.
   - Exemplo:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Exemplo: Avaliação da relevância em um agente de viagens

Veja um exemplo prático de como o Agente de Viagens pode avaliar a relevância das recomendações de viagem:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Pesquisa com intenção

Pesquisar com intenção envolve entender e interpretar o propósito ou objetivo subjacente à consulta de um usuário para recuperar e gerar as informações mais relevantes e úteis. Essa abordagem vai além de simplesmente corresponder palavras-chave e se concentra em compreender as necessidades e o contexto reais do usuário.

#### Conceitos-chave na pesquisa com intenção

1. **Compreensão da intenção do usuário**:
   - A intenção do usuário pode ser categorizada em três tipos principais: informativa, navegacional e transacional.
     - **Intenção informativa**: O usuário busca informações sobre um tópico (por exemplo, "Quais são os melhores museus de Paris?").
     - **Intenção navegacional**: O usuário quer navegar até um site ou página específica (por exemplo, "site oficial do Museu do Louvre").
     - **Intenção transacional**: O usuário pretende realizar uma transação, como reservar um voo ou fazer uma compra (por exemplo, "Reservar um voo para Paris").

2. **Consciência do contexto**:
   - Analisar o contexto da consulta do usuário ajuda a identificar sua intenção com precisão. Isso inclui considerar interações anteriores, preferências do usuário e detalhes específicos da consulta atual.

3. **Processamento de Linguagem Natural (PLN)**:
   - Técnicas de PLN são usadas para entender e interpretar as consultas em linguagem natural fornecidas pelos usuários. Isso inclui tarefas como reconhecimento de entidades, análise de sentimento e análise sintática da consulta.

4. **Personalização**:
   - Personalizar os resultados da pesquisa com base no histórico, nas preferências e no feedback do usuário aumenta a relevância das informações recuperadas.

#### Exemplo prático: Pesquisa com intenção em um agente de viagens

Vamos usar o Agente de Viagens como exemplo para ver como a pesquisa com intenção pode ser implementada.

1. **Coleta das preferências do usuário**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Compreensão da intenção do usuário**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Consciência do contexto**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Pesquisar e personalizar resultados**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Exemplo de uso**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Geração de código como ferramenta

Agentes geradores de código usam modelos de IA para escrever e executar código, solucionar problemas complexos e automatizar tarefas.

### Agentes geradores de código

Agentes geradores de código usam modelos de IA generativa para escrever e executar código. Esses agentes podem solucionar problemas complexos, automatizar tarefas e fornecer informações valiosas ao gerar e executar código em várias linguagens de programação.

#### Aplicações práticas

1. **Geração automatizada de código**: Gere trechos de código para tarefas específicas, como análise de dados, web scraping ou aprendizado de máquina.
2. **SQL como RAG**: Use consultas SQL para recuperar e manipular dados de bancos de dados.
3. **Resolução de problemas**: Crie e execute código para resolver problemas específicos, como otimizar algoritmos ou analisar dados.

#### Exemplo: agente gerador de código para análise de dados

Imagine que você está projetando um agente gerador de código. Veja como ele poderia funcionar:

1. **Tarefa**: Analise um conjunto de dados para identificar tendências e padrões.
2. **Etapas**:
   - Carregue o conjunto de dados em uma ferramenta de análise de dados.
   - Gere consultas SQL para filtrar e agregar os dados.
   - Execute as consultas e recupere os resultados.
   - Use os resultados para gerar visualizações e insights.
3. **Recursos necessários**: Acesso ao conjunto de dados, ferramentas de análise de dados e recursos de SQL.
4. **Experiência**: Use os resultados de análises anteriores para melhorar a precisão e a relevância das análises futuras.

### Exemplo: agente gerador de código para agente de viagens

Neste exemplo, vamos projetar um agente gerador de código, o Travel Agent, para ajudar os usuários a planejar suas viagens gerando e executando código. Esse agente pode realizar tarefas como buscar opções de viagem, filtrar resultados e compilar um itinerário usando IA generativa.

#### Visão geral do agente gerador de código

1. **Coleta das preferências do usuário**: Coleta informações fornecidas pelo usuário, como destino, datas da viagem, orçamento e interesses.
2. **Geração de código para buscar dados**: Gera trechos de código para recuperar dados sobre voos, hotéis e atrações.
3. **Execução do código gerado**: Executa o código gerado para buscar informações em tempo real.
4. **Geração do itinerário**: Compila os dados obtidos em um plano de viagem personalizado.
5. **Ajustes com base no feedback**: Recebe o feedback do usuário e, se necessário, gera o código novamente para refinar os resultados.

#### Implementação passo a passo

1. **Coleta das preferências do usuário**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Geração de código para buscar dados**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Execução do código gerado**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Geração do itinerário**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Ajustes com base no feedback**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Aproveitamento da consciência ambiental e do raciocínio

Com base no esquema da tabela, é possível aprimorar o processo de geração de consultas aproveitando a consciência ambiental e o raciocínio.

Veja um exemplo de como isso pode ser feito:

1. **Compreensão do esquema**: O sistema compreenderá o esquema da tabela e usará essas informações para fundamentar a geração de consultas.
2. **Ajustes com base no feedback**: O sistema ajustará as preferências do usuário com base no feedback e raciocinará sobre quais campos do esquema precisam ser atualizados.
3. **Geração e execução de consultas**: O sistema gerará e executará consultas para buscar dados atualizados de voos e hotéis com base nas novas preferências.

Aqui está um exemplo atualizado de código Python que incorpora esses conceitos:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Explicação - Reserva com base no feedback

1. **Consciência do esquema**: O dicionário `schema` define como as preferências devem ser ajustadas com base no feedback. Ele inclui campos como `favorites` e `avoid`, com os ajustes correspondentes.
2. **Ajuste das preferências (método `adjust_based_on_feedback`)**: Esse método ajusta as preferências com base no feedback do usuário e no esquema.
3. **Ajustes com base no ambiente (método `adjust_based_on_environment`)**: Esse método personaliza os ajustes com base no esquema e no feedback.
4. **Geração e execução de consultas**: O sistema gera código para buscar dados atualizados de voos e hotéis com base nas preferências ajustadas e simula a execução dessas consultas.
5. **Geração do itinerário**: O sistema cria um itinerário atualizado com base nos novos dados de voos, hotéis e atrações.

Ao tornar o sistema consciente do ambiente e fazê-lo raciocinar com base no esquema, ele pode gerar consultas mais precisas e relevantes, levando a recomendações de viagem melhores e a uma experiência mais personalizada para o usuário.

### Uso do SQL como técnica de geração aumentada por recuperação (RAG)

SQL (Structured Query Language) é uma ferramenta poderosa para interagir com bancos de dados. Quando usado como parte de uma abordagem de geração aumentada por recuperação (RAG), o SQL pode recuperar dados relevantes de bancos de dados para embasar e gerar respostas ou ações em agentes de IA. Vamos explorar como o SQL pode ser usado como uma técnica de RAG no contexto do Travel Agent.

#### Conceitos principais

1. **Interação com bancos de dados**:
   - O SQL é usado para consultar bancos de dados, recuperar informações relevantes e manipular dados.
   - Exemplo: Buscar detalhes de voos, informações sobre hotéis e atrações em um banco de dados de viagens.

2. **Integração com RAG**:
   - As consultas SQL são geradas com base nas informações e preferências do usuário.
   - Os dados recuperados são então usados para gerar recomendações ou ações personalizadas.

3. **Geração dinâmica de consultas**:
   - O agente de IA gera consultas SQL dinâmicas com base no contexto e nas necessidades do usuário.
   - Exemplo: Personalizar consultas SQL para filtrar resultados com base no orçamento, nas datas e nos interesses.

#### Aplicações

- **Geração automatizada de código**: Gere trechos de código para tarefas específicas.
- **SQL como RAG**: Use consultas SQL para manipular dados.
- **Resolução de problemas**: Crie e execute código para resolver problemas.

**Exemplo**:
Um agente de análise de dados:

1. **Tarefa**: Analise um conjunto de dados para encontrar tendências.
2. **Etapas**:
   - Carregue o conjunto de dados.
   - Gere consultas SQL para filtrar os dados.
   - Execute as consultas e recupere os resultados.
   - Gere visualizações e insights.
3. **Recursos**: Acesso ao conjunto de dados, recursos de SQL.
4. **Experiência**: Use resultados anteriores para melhorar as análises futuras.

#### Exemplo prático: uso do SQL no Travel Agent

1. **Coleta das preferências do usuário**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Geração de consultas SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Execução de consultas SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Geração de recomendações**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Exemplos de consultas SQL

1. **Consulta de voos**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Consulta de hotéis**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Consulta de atrações**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Ao aproveitar o SQL como parte da técnica de geração aumentada por recuperação (RAG), agentes de IA como o Travel Agent podem recuperar e utilizar dinamicamente dados relevantes para fornecer recomendações precisas e personalizadas.

### Exemplo de metacognição

Para demonstrar uma implementação de metacognição, vamos criar um agente simples que *reflete sobre seu processo de tomada de decisão* ao resolver um problema. Neste exemplo, criaremos um sistema em que um agente tenta otimizar a escolha de um hotel, mas depois avalia seu próprio raciocínio e ajusta sua estratégia quando comete erros ou faz escolhas abaixo do ideal.

Vamos simular isso usando um exemplo básico em que o agente seleciona hotéis com base em uma combinação de preço e qualidade, mas "reflete" sobre suas decisões e se ajusta de acordo.

#### Como isso ilustra a metacognição:

1. **Decisão inicial**: O agente escolherá o hotel mais barato, sem compreender o impacto na qualidade.
2. **Reflexão e avaliação**: Após a escolha inicial, o agente verificará se o hotel é uma escolha "ruim" usando o feedback do usuário. Se descobrir que a qualidade do hotel era baixa demais, refletirá sobre seu raciocínio.
3. **Ajuste da estratégia**: O agente ajusta sua estratégia com base na reflexão, mudando de "cheapest" para "highest_quality" e, assim, aprimorando seu processo de tomada de decisão nas iterações futuras.

Veja um exemplo:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Habilidades metacognitivas dos agentes

O aspecto principal aqui é a capacidade do agente de:
- Avaliar suas escolhas anteriores e seu processo de tomada de decisão.
- Ajustar sua estratégia com base nessa reflexão, ou seja, colocar a metacognição em prática.

Esta é uma forma simples de metacognição, na qual o sistema é capaz de ajustar seu processo de raciocínio com base no feedback interno.

### Conclusão

A metacognição é uma ferramenta poderosa que pode aprimorar significativamente os recursos dos agentes de IA. Ao incorporar processos metacognitivos, você pode projetar agentes mais inteligentes, adaptáveis e eficientes. Use os recursos adicionais para explorar ainda mais o fascinante mundo da metacognição em agentes de IA.

### Tem mais dúvidas sobre o padrão de design de metacognição?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar do horário de atendimento e obter respostas para suas dúvidas sobre agentes de IA.

## Lição anterior

[Padrão de design multiagente](../08-multi-agent/README.md)

## Próxima lição

[Agentes de IA em produção](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->