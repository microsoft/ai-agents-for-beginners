[![Conceção Multiagente](../../../translated_images/pt-PT/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Clique na imagem acima para ver o vídeo desta aula)_
# Metacognição em agentes de IA

## Introdução

O [notebook Python](./code_samples/09-python-agent-framework.ipynb) é executado num projeto Foundry através da sessão iniciada na CLI. Siga a [configuração do curso](../00-course-setup/README.md#verify-your-setup); a chave da API apresentada num exemplo separado mais abaixo não é necessária para o notebook.

Bem-vindo à aula sobre metacognição em agentes de IA! Este capítulo foi concebido para principiantes com curiosidade sobre a forma como os agentes de IA podem refletir sobre os seus próprios processos de pensamento. No final desta aula, compreenderá conceitos fundamentais e estará preparado para aplicar a metacognição na conceção de agentes de IA, com exemplos práticos.

## Objetivos de aprendizagem

Depois de concluir esta aula, será capaz de:

1. Compreender as implicações dos ciclos de raciocínio nas definições de agentes.
2. Utilizar técnicas de planeamento e avaliação para ajudar agentes autocorretivos.
3. Criar os seus próprios agentes, capazes de manipular código para realizar tarefas.

## Introdução à metacognição

A metacognição refere-se a processos cognitivos de ordem superior que envolvem pensar sobre o próprio pensamento. Para os agentes de IA, isto significa serem capazes de avaliar e ajustar as suas ações com base na autoconsciência e em experiências passadas. A metacognição, ou «pensar sobre o pensamento», é um conceito importante no desenvolvimento de sistemas de IA agêntica. Envolve sistemas de IA conscientes dos seus próprios processos internos e capazes de monitorizar, regular e adaptar o seu comportamento em conformidade. Tal como fazemos quando lemos o ambiente ou analisamos um problema. Esta autoconsciência pode ajudar os sistemas de IA a tomar melhores decisões, identificar erros e melhorar o seu desempenho ao longo do tempo — voltando a fazer a ligação ao teste de Turing e ao debate sobre se a IA vai dominar o mundo.

No contexto dos sistemas de IA agêntica, a metacognição pode ajudar a enfrentar vários desafios, tais como:
- Transparência: Garantir que os sistemas de IA conseguem explicar o seu raciocínio e as suas decisões.
- Raciocínio: Reforçar a capacidade dos sistemas de IA para sintetizar informações e tomar decisões fundamentadas.
- Adaptação: Permitir que os sistemas de IA se ajustem a novos ambientes e a condições em mudança.
- Perceção: Melhorar a precisão dos sistemas de IA no reconhecimento e interpretação de dados do seu ambiente.

### O que é a metacognição?

A metacognição, ou «pensar sobre o pensamento», é um processo cognitivo de ordem superior que envolve a autoconsciência e a autorregulação dos próprios processos cognitivos. No domínio da IA, a metacognição permite que os agentes avaliem e adaptem as suas estratégias e ações, melhorando a capacidade de resolver problemas e tomar decisões. Ao compreender a metacognição, pode conceber agentes de IA que não são apenas mais inteligentes, mas também mais adaptáveis e eficientes. Na verdadeira metacognição, veria a IA a raciocinar explicitamente sobre o seu próprio raciocínio.

Exemplo: «Dei prioridade aos voos mais baratos porque… Talvez esteja a perder voos diretos, por isso vou verificar novamente.».
Acompanhar como ou por que motivo escolheu uma determinada rota.
- Registar que cometeu erros por ter confiado demasiado nas preferências do utilizador da última vez e, por isso, alterar a estratégia de tomada de decisões, não apenas a recomendação final.
- Diagnosticar padrões como: «Sempre que vejo o utilizador mencionar “demasiada gente”, não devo limitar-me a remover determinadas atrações; também devo refletir sobre o facto de o meu método de escolha das “principais atrações” ser falho se as ordenar sempre por popularidade.»

### Importância da metacognição nos agentes de IA

A metacognição desempenha um papel crucial na conceção de agentes de IA por vários motivos:

![Importância da metacognição](../../../translated_images/pt-PT/importance-of-metacognition.b381afe9aae352f7.webp)

- Autorreflexão: Os agentes podem avaliar o seu próprio desempenho e identificar áreas a melhorar.
- Adaptabilidade: Os agentes podem modificar as suas estratégias com base em experiências passadas e em ambientes em mudança.
- Correção de erros: Os agentes podem detetar e corrigir erros de forma autónoma, obtendo resultados mais precisos.
- Gestão de recursos: Os agentes podem otimizar a utilização de recursos, como o tempo e a capacidade computacional, planeando e avaliando as suas ações.

## Componentes de um agente de IA

Antes de abordar os processos metacognitivos, é essencial compreender os componentes básicos de um agente de IA. Um agente de IA é normalmente composto por:

- Persona: A personalidade e as características do agente, que definem a forma como interage com os utilizadores.
- Ferramentas: As capacidades e funções que o agente pode executar.
- Competências: Os conhecimentos e a experiência que o agente possui.

Estes componentes funcionam em conjunto para criar uma «unidade de especialização» capaz de realizar tarefas específicas.

**Exemplo**:
Considere um agente de viagens: um serviço de agentes que não só planeia as suas férias, como também ajusta o seu percurso com base em dados em tempo real e em experiências anteriores de viagens dos clientes.

### Exemplo: metacognição num serviço de agente de viagens

Imagine que está a conceber um serviço de agente de viagens baseado em IA. Este agente, «Agente de Viagens», ajuda os utilizadores a planear as suas férias. Para incorporar a metacognição, os agentes de viagens têm de avaliar e ajustar as suas ações com base na autoconsciência e em experiências passadas. Eis como a metacognição pode desempenhar um papel:

#### Tarefa atual

A tarefa atual consiste em ajudar um utilizador a planear uma viagem a Paris.

#### Passos para concluir a tarefa

1. **Recolher as preferências do utilizador**: Perguntar ao utilizador as datas da viagem, o orçamento, os interesses (por exemplo, museus, gastronomia, compras) e quaisquer requisitos específicos.
2. **Obter informações**: Procurar opções de voos, alojamentos, atrações e restaurantes que correspondam às preferências do utilizador.
3. **Gerar recomendações**: Fornecer um itinerário personalizado com detalhes dos voos, reservas de hotel e atividades sugeridas.
4. **Ajustar com base no feedback**: Pedir ao utilizador que dê feedback sobre as recomendações e fazer os ajustes necessários.

#### Recursos necessários

- Acesso a bases de dados de reservas de voos e hotéis.
- Informações sobre atrações e restaurantes de Paris.
- Dados de feedback dos utilizadores de interações anteriores.

#### Experiência e autorreflexão

O Agente de Viagens utiliza a metacognição para avaliar o seu desempenho e aprender com experiências passadas. Por exemplo:

1. **Analisar o feedback dos utilizadores**: O Agente de Viagens analisa o feedback dos utilizadores para determinar quais as recomendações que foram bem recebidas e quais não foram. Ajusta as sugestões futuras em conformidade.
2. **Adaptabilidade**: Se um utilizador tiver mencionado anteriormente que não gosta de lugares apinhados, o Agente de Viagens evitará recomendar locais turísticos populares durante as horas de maior afluência.
3. **Correção de erros**: Se o Agente de Viagens tiver cometido um erro numa reserva anterior, como sugerir um hotel que estava lotado, aprende a verificar a disponibilidade de forma mais rigorosa antes de fazer recomendações.

#### Exemplo prático para programadores

Eis um exemplo simplificado de como poderá ser o código do Agente de Viagens ao incorporar metacognição:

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

#### Porque é que a metacognição é importante

- **Autorreflexão**: Os agentes podem analisar o seu desempenho e identificar áreas a melhorar.
- **Adaptabilidade**: Os agentes podem modificar as estratégias com base no feedback e em condições em mudança.
- **Correção de erros**: Os agentes podem detetar e corrigir erros de forma autónoma.
- **Gestão de recursos**: Os agentes podem otimizar a utilização de recursos, como o tempo e a capacidade computacional.

Ao incorporar a metacognição, o Agente de Viagens pode fornecer recomendações de viagem mais personalizadas e precisas, melhorando a experiência geral do utilizador.

---

## 2. Planeamento em agentes

O planeamento é uma componente fundamental do comportamento dos agentes de IA. Consiste em definir os passos necessários para alcançar um objetivo, tendo em conta o estado atual, os recursos e os possíveis obstáculos.

### Elementos do planeamento

- **Tarefa atual**: Definir claramente a tarefa.
- **Passos para concluir a tarefa**: Dividir a tarefa em passos fáceis de gerir.
- **Recursos necessários**: Identificar os recursos necessários.
- **Experiência**: Utilizar experiências passadas para orientar o planeamento.

**Exemplo**:
Eis os passos que o Agente de Viagens tem de seguir para ajudar um utilizador a planear eficazmente a sua viagem:

### Passos para o Agente de Viagens

1. **Recolher as preferências do utilizador**
   - Perguntar ao utilizador detalhes sobre as datas da viagem, o orçamento, os interesses e quaisquer requisitos específicos.
   - Exemplos: «Quando está a planear viajar?» «Qual é o intervalo do seu orçamento?» «Que atividades gosta de fazer nas férias?»

2. **Obter informações**
   - Procurar opções de viagem relevantes com base nas preferências do utilizador.
   - **Voos**: Procurar voos disponíveis dentro do orçamento do utilizador e nas datas de viagem da sua preferência.
   - **Alojamentos**: Encontrar hotéis ou alojamentos para arrendamento que correspondam às preferências do utilizador em termos de localização, preço e comodidades.
   - **Atrações e restaurantes**: Identificar atrações, atividades e opções de restauração populares que correspondam aos interesses do utilizador.

3. **Gerar recomendações**
   - Reunir as informações obtidas num itinerário personalizado.
   - Fornecer detalhes como opções de voos, reservas de hotel e atividades sugeridas, assegurando que as recomendações são adaptadas às preferências do utilizador.

4. **Apresentar o itinerário ao utilizador**
   - Partilhar o itinerário proposto com o utilizador para que o analise.
   - Exemplo: «Eis uma sugestão de itinerário para a sua viagem a Paris. Inclui os detalhes dos voos, as reservas de hotel e uma lista de atividades e restaurantes recomendados. Diga-me o que acha!»

5. **Recolher feedback**
   - Pedir ao utilizador que dê feedback sobre o itinerário proposto.
   - Exemplos: «Gosta das opções de voos?» «O hotel é adequado às suas necessidades?» «Há alguma atividade que gostaria de adicionar ou remover?»

6. **Ajustar com base no feedback**
   - Modificar o itinerário com base no feedback do utilizador.
   - Fazer as alterações necessárias às recomendações de voos, alojamento e atividades para corresponder melhor às preferências do utilizador.

7. **Confirmação final**
   - Apresentar o itinerário atualizado ao utilizador para confirmação final.
   - Exemplo: «Fiz os ajustes com base no seu feedback. Eis o itinerário atualizado. Está tudo bem assim?»

8. **Reservar e confirmar as reservas**
   - Assim que o utilizador aprovar o itinerário, avançar com a reserva de voos, alojamento e quaisquer atividades planeadas com antecedência.
   - Enviar os detalhes da confirmação ao utilizador.

9. **Prestar apoio contínuo**
   - Continuar disponível para ajudar o utilizador com quaisquer alterações ou pedidos adicionais antes e durante a viagem.
   - Exemplo: «Se precisar de mais alguma ajuda durante a viagem, não hesite em contactar-me a qualquer momento!»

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

Em primeiro lugar, vamos começar por compreender a diferença entre uma ferramenta RAG e o carregamento preventivo de contexto

![RAG vs carregamento de contexto](../../../translated_images/pt-PT/rag-vs-context.9eae588520c00921.webp)

### Geração aumentada por recuperação (RAG)

O RAG combina um sistema de recuperação com um modelo generativo. Quando é feita uma consulta, o sistema de recuperação obtém documentos ou dados relevantes de uma fonte externa, e essas informações recuperadas são utilizadas para complementar a entrada do modelo generativo. Isto ajuda o modelo a gerar respostas mais precisas e contextualmente relevantes.

Num sistema RAG, o agente recupera informações relevantes de uma base de conhecimentos e utiliza-as para gerar respostas ou ações adequadas.

### Abordagem RAG corretiva

A abordagem RAG corretiva centra-se na utilização de técnicas RAG para corrigir erros e melhorar a precisão dos agentes de IA. Isto envolve:

1. **Técnica de prompting**: Utilizar prompts específicos para orientar o agente na recuperação de informações relevantes.
2. **Ferramenta**: Implementar algoritmos e mecanismos que permitam ao agente avaliar a relevância das informações recuperadas e gerar respostas precisas.
3. **Avaliação**: Avaliar continuamente o desempenho do agente e fazer ajustes para melhorar a sua precisão e eficiência.

#### Exemplo: RAG corretivo num agente de pesquisa

Considere um agente de pesquisa que recupera informações da Web para responder às consultas dos utilizadores. A abordagem RAG corretiva poderá envolver:

1. **Técnica de prompting**: Formular consultas de pesquisa com base na entrada do utilizador.
2. **Ferramenta**: Utilizar algoritmos de processamento de linguagem natural e aprendizagem automática para ordenar e filtrar os resultados da pesquisa.
3. **Avaliação**: Analisar o feedback dos utilizadores para identificar e corrigir imprecisões nas informações recuperadas.

### RAG corretivo no Agente de Viagens

O RAG corretivo (geração aumentada por recuperação) melhora a capacidade da IA para recuperar e gerar informações, corrigindo simultaneamente quaisquer imprecisões. Vejamos como o Agente de Viagens pode utilizar a abordagem RAG corretiva para fornecer recomendações de viagem mais precisas e relevantes.

Isto envolve:

- **Técnica de prompting:** Utilizar prompts específicos para orientar o agente na recuperação de informações relevantes.
- **Ferramenta:** Implementar algoritmos e mecanismos que permitam ao agente avaliar a relevância das informações recuperadas e gerar respostas precisas.
- **Avaliação:** Avaliar continuamente o desempenho do agente e fazer ajustes para melhorar a sua precisão e eficiência.

#### Passos para implementar o RAG corretivo no Agente de Viagens

1. **Interação inicial com o utilizador**
   - O Agente de Viagens recolhe as preferências iniciais do utilizador, como o destino, as datas da viagem, o orçamento e os interesses.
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
   - O Agente de Viagens recupera informações sobre voos, alojamentos, atrações e restaurantes com base nas preferências do utilizador.
   - Exemplo:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Geração das recomendações iniciais**
   - O Agente de Viagens utiliza as informações recuperadas para gerar um itinerário personalizado.
   - Exemplo:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Recolha do feedback do utilizador**
   - O Agente de Viagens pede ao utilizador que dê feedback sobre as recomendações iniciais.
   - Exemplo:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Processo RAG corretivo**
   - **Técnica de prompting**: O Agente de Viagens formula novas consultas de pesquisa com base no feedback do utilizador.
     - Exemplo:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Ferramenta**: O Agente de Viagens utiliza algoritmos para ordenar e filtrar novos resultados da pesquisa, dando destaque à relevância com base no feedback do utilizador.
     - Exemplo:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Avaliação**: O Agente de Viagens avalia continuamente a relevância e a precisão das suas recomendações, analisando o feedback do utilizador e fazendo os ajustes necessários.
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

Eis um exemplo simplificado de código Python que incorpora a abordagem RAG corretiva no Agente de Viagens:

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

### Carregamento antecipado de contexto

O carregamento antecipado de contexto consiste em carregar contexto ou informações de base relevantes para o modelo antes de processar uma consulta. Isto significa que o modelo tem acesso a estas informações desde o início, o que pode ajudá-lo a gerar respostas mais informadas sem ter de obter dados adicionais durante o processo.

Eis um exemplo simplificado de como poderia ser um carregamento antecipado de contexto para uma aplicação de agente de viagens em Python:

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

1. **Inicialização (método `__init__`)**: A classe `TravelAgent` pré-carrega um dicionário com informações sobre destinos populares, como Paris, Tóquio, Nova Iorque e Sydney. Este dicionário inclui detalhes como o país, a moeda, a língua e as principais atrações de cada destino.

2. **Obtenção de informações (método `get_destination_info`)**: Quando um utilizador faz uma consulta sobre um destino específico, o método `get_destination_info` obtém as informações relevantes do dicionário de contexto pré-carregado.

Ao pré-carregar o contexto, a aplicação do agente de viagens pode responder rapidamente às consultas dos utilizadores sem ter de obter estas informações de uma fonte externa em tempo real. Isto torna a aplicação mais eficiente e reativa.

### Preparar o plano com um objetivo antes de iterar

Preparar um plano com um objetivo implica começar com um objetivo claro ou um resultado pretendido em mente. Ao definir este objetivo antecipadamente, o modelo pode usá-lo como princípio orientador ao longo do processo iterativo. Isto ajuda a garantir que cada iteração se aproxima da concretização do resultado pretendido, tornando o processo mais eficiente e direcionado.

Eis um exemplo de como poderia preparar um plano de viagem com um objetivo antes de iterar, para um agente de viagens em Python:

### Cenário

Um agente de viagens pretende planear umas férias personalizadas para um cliente. O objetivo é criar um itinerário de viagem que maximize a satisfação do cliente, com base nas suas preferências e no seu orçamento.

### Etapas

1. Definir as preferências e o orçamento do cliente.
2. Preparar o plano inicial com base nestas preferências.
3. Iterar para aperfeiçoar o plano, otimizando-o para a satisfação do cliente.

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

1. **Inicialização (método `__init__`)**: A classe `TravelAgent` é inicializada com uma lista de destinos potenciais, cada um com atributos como o nome, o custo e o tipo de atividade.

2. **Preparação do plano (método `bootstrap_plan`)**: Este método cria um plano de viagem inicial com base nas preferências e no orçamento do cliente. Percorre a lista de destinos e adiciona-os ao plano se corresponderem às preferências do cliente e couberem no orçamento.

3. **Correspondência com as preferências (método `match_preferences`)**: Este método verifica se um destino corresponde às preferências do cliente.

4. **Iteração do plano (método `iterate_plan`)**: Este método aperfeiçoa o plano inicial, tentando substituir cada destino do plano por uma opção mais adequada, tendo em conta as preferências e as limitações orçamentais do cliente.

5. **Cálculo do custo (método `calculate_cost`)**: Este método calcula o custo total do plano atual, incluindo um possível novo destino.

#### Exemplo de utilização

- **Plano inicial**: O agente de viagens cria um plano inicial com base nas preferências do cliente por visitas turísticas e num orçamento de 2000 $.
- **Plano aperfeiçoado**: O agente de viagens itera o plano, otimizando-o de acordo com as preferências e o orçamento do cliente.

Ao preparar o plano com um objetivo claro (por exemplo, maximizar a satisfação do cliente) e iterar para o aperfeiçoar, o agente de viagens pode criar um itinerário de viagem personalizado e otimizado para o cliente. Esta abordagem garante que o plano de viagem corresponde às preferências e ao orçamento do cliente desde o início e melhora a cada iteração.

### Aproveitar os LLM para reordenar e atribuir pontuações

Os Grandes Modelos de Linguagem (LLM) podem ser utilizados para reordenar e atribuir pontuações, avaliando a relevância e a qualidade dos documentos obtidos ou das respostas geradas. Eis como funciona:

**Obtenção:** A etapa inicial de obtenção recolhe um conjunto de documentos ou respostas candidatos com base na consulta.

**Reordenação:** O LLM avalia estes candidatos e volta a ordená-los com base na sua relevância e qualidade. Esta etapa garante que as informações mais relevantes e de maior qualidade são apresentadas em primeiro lugar.

**Atribuição de pontuações:** O LLM atribui pontuações a cada candidato, refletindo a sua relevância e qualidade. Isto ajuda a selecionar a melhor resposta ou documento para o utilizador.

Ao tirar partido dos LLM para reordenar e atribuir pontuações, o sistema pode fornecer informações mais precisas e relevantes para o contexto, melhorando a experiência geral do utilizador.

Eis um exemplo de como um agente de viagens poderia utilizar um Grande Modelo de Linguagem (LLM) para reordenar e atribuir pontuações a destinos de viagem com base nas preferências do utilizador, em Python:

#### Cenário - Viagem com base nas preferências

Um agente de viagens pretende recomendar os melhores destinos a um cliente com base nas suas preferências. O LLM ajudará a reordenar e a atribuir pontuações aos destinos, para garantir que são apresentadas as opções mais relevantes.

#### Etapas:

1. Recolher as preferências do utilizador.
2. Obter uma lista de destinos de viagem potenciais.
3. Utilizar o LLM para reordenar e atribuir pontuações aos destinos com base nas preferências do utilizador.

Eis como pode atualizar o exemplo anterior para utilizar os Serviços Azure OpenAI:

#### Requisitos

1. É necessária uma subscrição do Azure.
2. Crie um recurso Azure OpenAI e obtenha a sua chave de API.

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

#### Explicação do código - Preference Booker

1. **Inicialização**: A classe `TravelAgent` é inicializada com uma lista de destinos de viagem potenciais, cada um com atributos como o nome e a descrição.

2. **Obtenção de recomendações (método `get_recommendations`)**: Este método gera um pedido para o serviço Azure OpenAI com base nas preferências do utilizador e faz um pedido HTTP POST à API Azure OpenAI para obter destinos reordenados e classificados.

3. **Geração do pedido (método `generate_prompt`)**: Este método constrói um pedido para o Azure OpenAI, incluindo as preferências do utilizador e a lista de destinos. O pedido orienta o modelo para reordenar e atribuir pontuações aos destinos com base nas preferências fornecidas.

4. **Chamada à API**: A biblioteca `requests` é utilizada para fazer um pedido HTTP POST ao ponto de acesso da API Azure OpenAI. A resposta contém os destinos reordenados e classificados.

5. **Exemplo de utilização**: O agente de viagens recolhe as preferências do utilizador (por exemplo, interesse em visitas turísticas e diversidade cultural) e utiliza o serviço Azure OpenAI para obter recomendações de destinos de viagem reordenadas e classificadas.

Certifique-se de que substitui `your_azure_openai_api_key` pela sua chave de API Azure OpenAI e `https://your-endpoint.com/...` pelo URL do ponto de acesso real da sua implementação Azure OpenAI.

Ao tirar partido do LLM para reordenar e atribuir pontuações, o agente de viagens pode fornecer aos clientes recomendações de viagem mais personalizadas e relevantes, melhorando a sua experiência geral.

### RAG: técnica de prompting vs ferramenta

A Geração Aumentada por Recuperação (RAG) pode ser tanto uma técnica de prompting como uma ferramenta no desenvolvimento de agentes de IA. Compreender a distinção entre as duas pode ajudar a tirar melhor partido da RAG nos seus projetos.

#### RAG como técnica de prompting

**O que é?**

- Enquanto técnica de prompting, a RAG implica formular consultas ou pedidos específicos para orientar a obtenção de informações relevantes a partir de um grande corpus ou base de dados. Estas informações são depois utilizadas para gerar respostas ou ações.

**Como funciona:**

1. **Formular pedidos**: Criar pedidos ou consultas bem estruturados com base na tarefa em questão ou na entrada do utilizador.
2. **Obter informações**: Utilizar os pedidos para pesquisar dados relevantes numa base de conhecimentos ou num conjunto de dados preexistente.
3. **Gerar uma resposta**: Combinar as informações obtidas com modelos de IA generativa para produzir uma resposta abrangente e coerente.

**Exemplo num agente de viagens**:

- Entrada do utilizador: "Quero visitar museus em Paris."
- Pedido: "Encontre os melhores museus de Paris."
- Informações obtidas: Detalhes sobre o Museu do Louvre, o Musée d'Orsay, etc.
- Resposta gerada: "Eis alguns dos melhores museus de Paris: Museu do Louvre, Musée d'Orsay e Centre Pompidou."

#### RAG como ferramenta

**O que é?**

- Enquanto ferramenta, a RAG é um sistema integrado que automatiza o processo de obtenção e geração, facilitando aos programadores a implementação de funcionalidades complexas de IA sem terem de criar manualmente pedidos para cada consulta.

**Como funciona:**

1. **Integração**: Incorporar a RAG na arquitetura do agente de IA, permitindo-lhe tratar automaticamente das tarefas de obtenção e geração.
2. **Automatização**: A ferramenta gere todo o processo, desde a receção da entrada do utilizador até à geração da resposta final, sem exigir pedidos explícitos para cada etapa.
3. **Eficiência**: Melhora o desempenho do agente ao simplificar o processo de obtenção e geração, permitindo respostas mais rápidas e precisas.

**Exemplo num agente de viagens**:

- Entrada do utilizador: "Quero visitar museus em Paris."
- Ferramenta RAG: Obtém automaticamente informações sobre museus e gera uma resposta.
- Resposta gerada: "Eis alguns dos melhores museus de Paris: Museu do Louvre, Musée d'Orsay e Centre Pompidou."

### Comparação

| Aspeto                 | Técnica de prompting                                        | Ferramenta                                             |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual vs automática**| Formulação manual de pedidos para cada consulta.             | Processo automatizado de obtenção e geração.          |
| **Controlo**            | Oferece mais controlo sobre o processo de obtenção.          | Simplifica e automatiza a obtenção e a geração.       |
| **Flexibilidade**        | Permite pedidos personalizados com base em necessidades específicas. | Mais eficiente para implementações em grande escala.   |
| **Complexidade**         | Exige a criação e o aperfeiçoamento dos pedidos.             | Mais fácil de integrar na arquitetura de um agente de IA. |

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

A avaliação da relevância é um aspeto crucial do desempenho dos agentes de IA. Garante que as informações obtidas e geradas pelo agente são adequadas, precisas e úteis para o utilizador. Vamos explorar como avaliar a relevância em agentes de IA, incluindo exemplos e técnicas práticas.

#### Conceitos-chave na avaliação da relevância

1. **Consciência do contexto**:
   - O agente tem de compreender o contexto da consulta do utilizador para obter e gerar informações relevantes.
   - Exemplo: Se um utilizador pedir os "melhores restaurantes de Paris", o agente deve ter em conta as preferências do utilizador, como o tipo de cozinha e o orçamento.

2. **Precisão**:
   - As informações fornecidas pelo agente devem estar factualmente corretas e atualizadas.
   - Exemplo: Recomendar restaurantes atualmente abertos e com boas avaliações, em vez de opções desatualizadas ou encerradas.

3. **Intenção do utilizador**:
   - O agente deve inferir a intenção do utilizador por detrás da consulta para fornecer as informações mais relevantes.
   - Exemplo: Se um utilizador pedir "hotéis económicos", o agente deve dar prioridade a opções acessíveis.

4. **Ciclo de feedback**:
   - Recolher e analisar continuamente o feedback dos utilizadores ajuda o agente a aperfeiçoar o processo de avaliação da relevância.
   - Exemplo: Incorporar as classificações e o feedback dos utilizadores sobre recomendações anteriores para melhorar as respostas futuras.

#### Técnicas práticas para avaliar a relevância

1. **Pontuação de relevância**:
   - Atribuir uma pontuação de relevância a cada elemento obtido, com base no grau de correspondência com a consulta e as preferências do utilizador.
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
   - Filtrar os elementos irrelevantes e ordenar os restantes com base nas respetivas pontuações de relevância.
   - Exemplo:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Processamento de linguagem natural (NLP)**:
   - Utilizar técnicas de NLP para compreender a consulta do utilizador e obter informações relevantes.
   - Exemplo:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integração do feedback dos utilizadores**:
   - Recolher o feedback dos utilizadores sobre as recomendações fornecidas e utilizá-lo para ajustar as avaliações de relevância futuras.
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

#### Exemplo: avaliação da relevância num agente de viagens

Eis um exemplo prático de como o Travel Agent pode avaliar a relevância das recomendações de viagem:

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

### Pesquisa por intenção

Pesquisar por intenção implica compreender e interpretar o propósito ou objetivo subjacente à consulta de um utilizador, para obter e gerar as informações mais relevantes e úteis. Esta abordagem vai além da simples correspondência de palavras-chave e centra-se em compreender as necessidades e o contexto reais do utilizador.

#### Conceitos-chave na pesquisa por intenção

1. **Compreensão da intenção do utilizador**:
   - A intenção do utilizador pode ser categorizada em três tipos principais: informativa, navegacional e transacional.
     - **Intenção informativa**: O utilizador procura informações sobre um tema (por exemplo, "Quais são os melhores museus de Paris?").
     - **Intenção navegacional**: O utilizador pretende aceder a um site ou página específicos (por exemplo, "site oficial do Museu do Louvre").
     - **Intenção transacional**: O utilizador pretende realizar uma transação, como reservar um voo ou fazer uma compra (por exemplo, "Reservar um voo para Paris").

2. **Consciência do contexto**:
   - Analisar o contexto da consulta do utilizador ajuda a identificar corretamente a sua intenção. Isto inclui ter em conta interações anteriores, preferências do utilizador e os detalhes específicos da consulta atual.

3. **Processamento de linguagem natural (NLP)**:
   - São utilizadas técnicas de NLP para compreender e interpretar as consultas em linguagem natural fornecidas pelos utilizadores. Isto inclui tarefas como o reconhecimento de entidades, a análise de sentimentos e a análise sintática de consultas.

4. **Personalização**:
   - Personalizar os resultados da pesquisa com base no histórico, nas preferências e no feedback do utilizador aumenta a relevância das informações obtidas.

#### Exemplo prático: pesquisa por intenção no Travel Agent

Vejamos o Travel Agent como exemplo para perceber como se pode implementar a pesquisa por intenção.

1. **Recolha das preferências do utilizador**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Compreensão da intenção do utilizador**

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

5. **Exemplo de utilização**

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

## 4. Gerar código como ferramenta

Os agentes de geração de código utilizam modelos de IA para escrever e executar código, resolver problemas complexos e automatizar tarefas.

### Agentes de geração de código

Os agentes de geração de código utilizam modelos de IA generativa para escrever e executar código. Estes agentes podem resolver problemas complexos, automatizar tarefas e fornecer informações valiosas, gerando e executando código em várias linguagens de programação.

#### Aplicações práticas

1. **Geração automática de código**: Gerar fragmentos de código para tarefas específicas, como análise de dados, extração de dados da Web ou aprendizagem automática.
2. **SQL como RAG**: Utilizar consultas SQL para obter e manipular dados de bases de dados.
3. **Resolução de problemas**: Criar e executar código para resolver problemas específicos, como otimizar algoritmos ou analisar dados.

#### Exemplo: agente de geração de código para análise de dados

Imagine que está a conceber um agente de geração de código. Eis como poderia funcionar:

1. **Tarefa**: Analisar um conjunto de dados para identificar tendências e padrões.
2. **Passos**:
   - Carregar o conjunto de dados numa ferramenta de análise de dados.
   - Gerar consultas SQL para filtrar e agregar os dados.
   - Executar as consultas e obter os resultados.
   - Utilizar os resultados para gerar visualizações e conclusões.
3. **Recursos necessários**: Acesso ao conjunto de dados, ferramentas de análise de dados e capacidades de SQL.
4. **Experiência**: Utilizar resultados de análises anteriores para melhorar a exatidão e a relevância das análises futuras.

### Exemplo: agente de geração de código para um agente de viagens

Neste exemplo, vamos conceber um agente de geração de código, Travel Agent, para ajudar os utilizadores a planear as suas viagens através da geração e execução de código. Este agente pode tratar de tarefas como obter opções de viagem, filtrar resultados e compilar um itinerário utilizando IA generativa.

#### Descrição geral do agente de geração de código

1. **Recolha das preferências do utilizador**: Recolhe informações fornecidas pelo utilizador, como o destino, as datas da viagem, o orçamento e os interesses.
2. **Geração de código para obter dados**: Gera fragmentos de código para obter dados sobre voos, hotéis e atrações.
3. **Execução do código gerado**: Executa o código gerado para obter informações em tempo real.
4. **Geração do itinerário**: Compila os dados obtidos num plano de viagem personalizado.
5. **Ajustes com base no feedback**: Recebe feedback do utilizador e, se necessário, gera novamente o código para aperfeiçoar os resultados.

#### Implementação passo a passo

1. **Recolha das preferências do utilizador**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Geração de código para obter dados**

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

### Tirar partido da consciência do ambiente e do raciocínio

A geração de consultas pode, de facto, ser melhorada com base no esquema da tabela, tirando partido da consciência do ambiente e do raciocínio.

Eis um exemplo de como o fazer:

1. **Compreensão do esquema**: O sistema compreenderá o esquema da tabela e utilizará esta informação para fundamentar a geração de consultas.
2. **Ajustes com base no feedback**: O sistema ajustará as preferências do utilizador com base no feedback e determinará quais os campos do esquema que precisam de ser atualizados.
3. **Geração e execução de consultas**: O sistema gerará e executará consultas para obter dados atualizados sobre voos e hotéis com base nas novas preferências.

Eis um exemplo atualizado de código Python que incorpora estes conceitos:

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

#### Explicação - Reservar com base no feedback

1. **Consciência do esquema**: O dicionário `schema` define como as preferências devem ser ajustadas com base no feedback. Inclui campos como `favorites` e `avoid`, com os ajustes correspondentes.
2. **Ajuste das preferências (método `adjust_based_on_feedback`)**: Este método ajusta as preferências com base no feedback do utilizador e no esquema.
3. **Ajustes com base no ambiente (método `adjust_based_on_environment`)**: Este método personaliza os ajustes com base no esquema e no feedback.
4. **Geração e execução de consultas**: O sistema gera código para obter dados atualizados sobre voos e hotéis com base nas preferências ajustadas e simula a execução destas consultas.
5. **Geração do itinerário**: O sistema cria um itinerário atualizado com base nos novos dados sobre voos, hotéis e atrações.

Ao tornar o sistema consciente do ambiente e ao utilizar o esquema como base para o raciocínio, é possível gerar consultas mais exatas e relevantes, o que resulta em melhores recomendações de viagem e numa experiência mais personalizada para o utilizador.

### Utilizar SQL como técnica de geração aumentada por recuperação (RAG)

SQL (Structured Query Language) é uma ferramenta poderosa para interagir com bases de dados. Quando utilizado como parte de uma abordagem de geração aumentada por recuperação (RAG), o SQL pode obter dados relevantes de bases de dados para fundamentar e gerar respostas ou ações em agentes de IA. Vamos explorar como o SQL pode ser utilizado como técnica RAG no contexto do Travel Agent.

#### Conceitos principais

1. **Interação com bases de dados**:
   - O SQL é utilizado para consultar bases de dados, obter informações relevantes e manipular dados.
   - Exemplo: Obter detalhes de voos, informações sobre hotéis e atrações de uma base de dados de viagens.

2. **Integração com RAG**:
   - As consultas SQL são geradas com base nas informações e preferências do utilizador.
   - Os dados obtidos são então utilizados para gerar recomendações ou ações personalizadas.

3. **Geração dinâmica de consultas**:
   - O agente de IA gera consultas SQL dinâmicas com base no contexto e nas necessidades do utilizador.
   - Exemplo: Personalizar consultas SQL para filtrar resultados com base no orçamento, nas datas e nos interesses.

#### Aplicações

- **Geração automática de código**: Gerar fragmentos de código para tarefas específicas.
- **SQL como RAG**: Utilizar consultas SQL para manipular dados.
- **Resolução de problemas**: Criar e executar código para resolver problemas.

**Exemplo**:
Um agente de análise de dados:

1. **Tarefa**: Analisar um conjunto de dados para encontrar tendências.
2. **Passos**:
   - Carregar o conjunto de dados.
   - Gerar consultas SQL para filtrar os dados.
   - Executar as consultas e obter os resultados.
   - Gerar visualizações e conclusões.
3. **Recursos**: Acesso ao conjunto de dados, capacidades de SQL.
4. **Experiência**: Utilizar resultados anteriores para melhorar as análises futuras.

#### Exemplo prático: utilizar SQL no Travel Agent

1. **Recolha das preferências do utilizador**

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

Ao tirar partido do SQL como parte da técnica de geração aumentada por recuperação (RAG), os agentes de IA, como o Travel Agent, podem obter e utilizar dados relevantes de forma dinâmica para fornecer recomendações exatas e personalizadas.

### Exemplo de metacognição

Para demonstrar uma implementação de metacognição, vamos criar um agente simples que *reflete sobre o seu processo de tomada de decisões* enquanto resolve um problema. Neste exemplo, vamos construir um sistema em que um agente tenta otimizar a escolha de um hotel, mas depois avalia o seu próprio raciocínio e ajusta a sua estratégia quando comete erros ou faz escolhas subótimas.

Vamos simular esta situação com um exemplo básico em que o agente seleciona hotéis com base numa combinação de preço e qualidade, mas «reflete» sobre as suas decisões e ajusta-as em conformidade.

#### Como ilustra isto a metacognição:

1. **Decisão inicial**: O agente escolherá o hotel mais barato, sem compreender o impacto da qualidade.
2. **Reflexão e avaliação**: Após a escolha inicial, o agente verificará, com base no feedback do utilizador, se o hotel é uma má escolha. Se concluir que a qualidade do hotel era demasiado baixa, refletirá sobre o seu raciocínio.
3. **Ajuste da estratégia**: Com base na reflexão, o agente ajusta a sua estratégia, passando de «mais barato» para «maior_qualidade», melhorando assim o seu processo de tomada de decisões em iterações futuras.

Eis um exemplo:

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

#### Capacidades de metacognição dos agentes

O essencial é a capacidade do agente para:
- Avaliar as suas escolhas anteriores e o processo de tomada de decisões.
- Ajustar a sua estratégia com base nessa reflexão, ou seja, pôr em prática a metacognição.

Esta é uma forma simples de metacognição, em que o sistema é capaz de ajustar o seu processo de raciocínio com base no feedback interno.

### Conclusão

A metacognição é uma ferramenta poderosa que pode melhorar significativamente as capacidades dos agentes de IA. Ao incorporar processos metacognitivos, pode conceber agentes mais inteligentes, adaptáveis e eficientes. Utilize os recursos adicionais para explorar mais aprofundadamente o fascinante mundo da metacognição nos agentes de IA.

### Tem mais perguntas sobre o padrão de conceção da metacognição?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Lição anterior

[Padrão de conceção multiagente](../08-multi-agent/README.md)

## Lição seguinte

[Agentes de IA em produção](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->