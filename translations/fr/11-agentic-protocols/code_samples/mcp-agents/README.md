# Créer des systèmes de communication d’agent à agent avec MCP

> Cet exemple utilise le SDK Python MCP 2.3.0 pour présenter Streamable HTTP, les mises à jour de progression, la sollicitation humaine et un magasin d’événements en mémoire. Il ne conserve pas les sessions client après le redémarrage du processus. L’échantillonnage initié par le serveur n’est pas utilisé ; connectez directement un fournisseur de modèles lorsque le serveur a besoin de contenu généré par un modèle.

MCP fournit un moyen standard pour que les hôtes se connectent aux outils et aux données. Cet exemple met l’accent sur les modèles actuels du SDK pour Streamable HTTP, les notifications de progression et la sollicitation. Pour obtenir les recommandations actuelles sur l’intégration d’Agent Framework, consultez le [guide de migration du SDK MCP 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Le client autonome utilise `ClientSession` pour illustrer directement les rappels de progression et de sollicitation au niveau du protocole. Cette approche est distincte de l’injection d’une session de bas niveau dans un outil MCP d’Agent Framework ; pour les outils MCP gérés par le framework, utilisez le cycle de vie de haut niveau `mcp.Client` décrit dans le guide de migration.

## L’agent/et l’idée fausse concernant les outils

À mesure que davantage de développeurs explorent des outils dotés de comportements agentiques (qui s’exécutent longtemps, peuvent nécessiter des informations supplémentaires en cours d’exécution, etc.), une idée fausse courante consiste à croire que MCP ne convient pas, principalement parce que les premiers exemples de sa primitive d’outil se concentraient sur de simples échanges requête-réponse.

Les outils MCP peuvent prendre en charge des comportements agentiques de longue durée lorsque l’hôte et le serveur implémentent les fonctionnalités de protocole correspondantes :

- **Diffusion en continu et résultats partiels**: Mises à jour de progression en temps réel pendant l’exécution
- **Relecture des événements**: Un serveur peut fournir un magasin d’événements pour les flux de reconnexion pris en charge ; le magasin de cet exemple est en mémoire et n’est pas durable.
- **Durabilité**: Des ressources persistantes peuvent conserver l’état des tâches après le redémarrage du serveur si elles reposent sur un stockage durable.
- **Interactions à plusieurs tours**: La sollicitation permet à un serveur de demander une intervention humaine. Pour du contenu généré par un modèle, appelez directement un fournisseur plutôt que de mettre en place de nouvelles intégrations d’échantillonnage initiées par le serveur.

Ces fonctionnalités peuvent être combinées pour créer des applications agentiques complexes et multi-agents, toutes déployées sur le protocole MCP.

Pour référence, nous appellerons « outil » un agent disponible sur un serveur MCP. Cela implique l’existence d’une application hôte qui implémente un client MCP établissant une session avec le serveur MCP et pouvant appeler l’agent.

## Qu’est-ce qui rend un outil MCP « agentique » ?

Avant d’aborder l’implémentation, déterminons les capacités d’infrastructure nécessaires à la prise en charge d’agents de longue durée.

> Nous définirons un agent comme une entité capable de fonctionner de manière autonome pendant de longues périodes et de gérer des tâches complexes pouvant nécessiter plusieurs interactions ou des ajustements fondés sur des retours en temps réel.

### 1. Diffusion en continu et résultats partiels

Les modèles traditionnels de requête-réponse ne conviennent pas aux tâches de longue durée. Les agents doivent pouvoir fournir :

- Des mises à jour de progression en temps réel
- Des résultats intermédiaires

**Prise en charge par MCP**: Les notifications de mise à jour des ressources permettent de diffuser des résultats partiels, mais cela nécessite une conception minutieuse afin d’éviter les conflits avec le modèle requête/réponse 1:1 de JSON-RPC.

| Fonctionnalité                    | Cas d’utilisation                                                                                                                                                                       | Prise en charge par MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Mises à jour de progression en temps réel | Un utilisateur demande une migration de base de code. L’agent diffuse sa progression : « 10 % - Analyse des dépendances... 25 % - Conversion des fichiers TypeScript... 50 % - Mise à jour des imports... »          | ✅ Notifications de progression                                                                  |
| Résultats partiels            | La tâche « Générer un livre » diffuse des résultats partiels, par exemple : 1) Plan de l’intrigue, 2) Liste des chapitres, 3) Chaque chapitre dès qu’il est terminé. L’hôte peut examiner, annuler ou réorienter le travail à tout moment. | ✅ Les notifications peuvent être « étendues » pour inclure des résultats partiels ; voir les propositions des PR 383 et 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 1 :</strong> Ce diagramme illustre la façon dont un agent MCP diffuse des mises à jour de progression en temps réel et des résultats partiels à l’application hôte pendant une tâche de longue durée, permettant à l’utilisateur de suivre l’exécution en temps réel.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Reprise après interruption

Les agents doivent gérer avec élégance les interruptions réseau :

- Se reconnecter après une (déconnexion du) client
- Reprendre là où ils en étaient (remise des messages)

**Prise en charge par MCP**: Streamable HTTP peut rejouer les événements stockés lorsque le serveur fournit un magasin d’événements. Le `SimpleEventStore` de ce dépôt est en mémoire : son contenu est donc perdu à l’arrêt du serveur. Les exemples de client du SDK 2.x présentés ici couvrent les connexions actives ; ils ne conservent pas les identifiants de session client et ne reprennent pas un processus client après un redémarrage.

| Fonctionnalité      | Cas d’utilisation                                                                                                                                                   | Prise en charge par MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Relecture des événements | Un client se reconnecte alors que le serveur est toujours en cours d’exécution et demande les événements suivant un identifiant d’événement stocké. | ✅ Streamable HTTP peut rejouer les événements lorsqu’un magasin d’événements est configuré ; cet exemple utilise un stockage en mémoire. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 2 :</strong> Ce diagramme montre le modèle de relecture des événements côté serveur. Le magasin en mémoire de l’exemple ne survit pas au redémarrage du serveur, et son client ne conserve pas l’état de session.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Durabilité

Les agents de longue durée ont besoin d’un état persistant :

- Les résultats sont conservés après le redémarrage du serveur
- L’état peut être récupéré hors bande
- Suivi de la progression entre les sessions

**Prise en charge par MCP**: MCP prend désormais en charge un type de retour « lien vers une ressource » pour les appels d’outils. Une approche possible consiste à concevoir un outil qui crée une ressource et renvoie immédiatement un lien vers celle-ci. L’outil peut poursuivre le traitement de la tâche en arrière-plan et mettre à jour la ressource. Le client peut alors choisir d’interroger l’état de cette ressource pour obtenir des résultats partiels ou complets (selon les mises à jour de ressource fournies par le serveur,) ou de s’abonner à la ressource pour recevoir des notifications de mise à jour.

Une limite de cette approche est que l’interrogation des ressources ou l’abonnement aux mises à jour peut consommer des ressources et avoir des conséquences à grande échelle. Une proposition communautaire est en cours (qui, notamment, #992) étudie la possibilité d’inclure des webhooks ou des déclencheurs que le serveur pourrait appeler pour notifier le client/hôte des mises à jour.

| Fonctionnalité    | Cas d’utilisation                                                                                                                                        | Prise en charge par MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durabilité | Le serveur plante pendant une tâche de migration de données. Les résultats et la progression sont conservés après le redémarrage ; le client peut consulter l’état et reprendre à partir de la ressource persistante. | ✅ Liens vers des ressources avec stockage persistant et notifications d’état |

Une approche courante consiste aujourd’hui à concevoir un outil qui crée une ressource et renvoie immédiatement un lien vers celle-ci. L’outil peut traiter la tâche en arrière-plan, émettre des notifications de ressource servant de mises à jour de progression ou contenant des résultats partiels, et mettre à jour le contenu de la ressource au besoin.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 3 :</strong> Ce diagramme montre comment les agents MCP utilisent des ressources persistantes et des notifications d’état pour garantir que les tâches de longue durée survivent aux redémarrages du serveur, permettant aux clients de vérifier la progression et de récupérer les résultats même après une panne.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Interactions à plusieurs tours

Les agents ont souvent besoin d’informations supplémentaires en cours d’exécution :

- Demande de clarification ou approbation humaine
- Assistance par IA pour les décisions complexes
- Ajustement dynamique des paramètres

**Prise en charge par MCP**: La sollicitation permet de recueillir des informations auprès d’une personne. Le guide de migration d’Agent Framework déconseille les nouvelles intégrations d’échantillonnage MCP initiées par le serveur ; lorsque du contenu généré par l’IA est nécessaire, appelez directement le fournisseur de modèles depuis le serveur.

| Fonctionnalité                 | Cas d’utilisation                                                                                                                                     | Prise en charge par MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interactions à plusieurs tours | Un agent de réservation de voyages demande à l’utilisateur de confirmer le prix avant de finaliser la réservation. | ✅ Sollicitation pour recueillir des informations humaines |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 4 :</strong> Ce diagramme illustre comment un serveur MCP peut demander une intervention humaine en cours d’exécution ; les appels au modèle restent de la responsabilité du/fournisseur de l’application.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Implémenter des agents de longue durée sur MCP - Présentation du code

Cet exemple utilise le SDK Python MCP 2.3.0 avec Streamable HTTP. Il présente les notifications de progression et la sollicitation ; le serveur inclut également un magasin d’événements en mémoire pour illustrer la relecture des événements. Le client interactif ne conserve pas les identifiants de session et ne reprend pas après le redémarrage d’un processus.

Plus précisément, nous implémentons un serveur doté de deux outils d’agent principaux :

- **Agent de voyage** - Simule un service de réservation de voyages avec confirmation du prix par sollicitation
- **Agent de recherche** - Simule un flux de recherche et indique qu’il n’interroge ni sources ni modèle

Les deux outils illustrent les mises à jour de progression. L’outil de voyage demande également une confirmation humaine au moyen de la sollicitation. L’outil de recherche évite délibérément l’échantillonnage initié par le serveur ; en production, les serveurs doivent appeler directement leur fournisseur de modèles.

### Concepts clés de l’implémentation

Les sections suivantes présentent l’implémentation des agents côté serveur et la gestion côté client hôte pour chaque fonctionnalité :

#### Diffusion en continu et mises à jour de progression - État des tâches en temps réel

La diffusion en continu permet aux agents de fournir des mises à jour de progression en temps réel pendant les tâches de longue durée, afin que les utilisateurs soient informés de l’état de la tâche et des résultats intermédiaires.

**Implémentation du serveur (l’agent envoie des notifications de progression):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implémentation du client (l’hôte reçoit les mises à jour de progression):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Sollicitation - Demande d’informations à l’utilisateur

La sollicitation permet aux agents de demander des informations à l’utilisateur en cours d’exécution. Elle est essentielle pour obtenir des confirmations, des clarifications ou des approbations pendant les tâches de longue durée.

**Implémentation du serveur (l’agent demande une confirmation):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Implémentation du client (l’hôte fournit un rappel de sollicitation):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Appels au modèle

Dans cet exemple, l’outil de recherche est une démonstration du protocole, et non un chercheur doté d’IA : il simule la progression et indique explicitement qu’il n’a interrogé ni sources ni modèle. Lorsqu’un serveur a besoin de contenu généré par un modèle, il doit appeler directement le fournisseur configuré. Le guide de migration actuel d’Agent Framework déconseille les nouvelles intégrations d’échantillonnage MCP initiées par le serveur.

#### Relecture des événements avec un magasin d’événements

Le serveur transmet un `EventStore` à `MCPServer.streamable_http_app` afin que le transport puisse rejouer les événements stockés. `SimpleEventStore` est en mémoire et n’existe que pendant la durée de vie du processus serveur. Les clients du SDK 2.x de cet exemple ne conservent pas les identifiants de session et ne reprennent pas après le redémarrage d’un processus client.

**Implémentation du magasin d’événements (le serveur conserve l’état de session):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

L’application hôte peut se reconnecter et demander la relecture si elle conserve l’état de transport requis. Cet exemple ne met volontairement pas en œuvre la persistance de l’état côté client ; les applications de production doivent utiliser le cycle de vie actuel du SDK et un magasin de tâches durable plutôt que de reprendre un ancien modèle de fichier de jeton.

### Organisation du code

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 5 :</strong> Architecture d’un système d’agents basé sur MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Fichiers clés:**

- **`server/server.py`** - Serveur MCP avec confirmation de voyage, recherche simulée, mises à jour de progression et stockage d’événements facultatif
- **`client/client.py`** - Client interactif du SDK MCP 2.x utilisant les API actuelles de Streamable HTTP, de progression et de sollicitation
- **`client/long_running_client.py`** - Démonstration non interactive des notifications de progression
- **`server/event_store.py`** - Implémentations de magasins d’événements en mémoire et SQLite

## Étendre MCP à la communication multi-agents

L’implémentation ci-dessus peut être étendue aux systèmes multi-agents en améliorant l’intelligence et le périmètre de l’application hôte :

- **Décomposition intelligente des tâches**: L’hôte analyse les demandes complexes des utilisateurs et les divise en sous-tâches destinées à différents agents spécialisés
- **Coordination multi-serveurs**: L’hôte maintient des connexions à plusieurs serveurs MCP, chacun exposant différentes capacités d’agent
- **Gestion de l’état des tâches**: L’hôte suit la progression de plusieurs tâches d’agent simultanées et gère les dépendances ainsi que l’ordonnancement
- **Résilience et nouvelles tentatives**: L’hôte gère les défaillances, met en œuvre une logique de nouvelle tentative et réachemine les tâches lorsque des agents deviennent indisponibles
- **Synthèse des résultats**: L’hôte combine les sorties de plusieurs agents pour produire des résultats finaux cohérents

L’hôte évolue d’un simple client à un orchestrateur intelligent, coordonnant des capacités d’agent distribuées tout en conservant les mêmes fondations protocolaires MCP.

## Conclusion

Les outils MCP peuvent exposer la progression et demander des informations à l’utilisateur sans prendre en charge les responsabilités de l’hôte concernant le fournisseur de modèles. Veillez à expliciter l’état du client/et du serveur, et utilisez un stockage durable lorsqu’une tâche doit survivre au redémarrage d’un processus.

## Pour commencer

Prêt à créer votre propre système agent à agent ? Suivez ces étapes :

### 1. Exécuter la démonstration

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Commandes disponibles en mode interactif:**

- `travel_agent` - Réserver un voyage avec confirmation du prix par sollicitation
- `research_agent` - Simuler un flux de recherche (aucune source ni aucun modèle n’est interrogé)
- `list` - Afficher tous les outils disponibles
- `help` - Afficher l’aide détaillée sur les commandes
- `quit` - Quitter le client

Exécutez la courte démonstration de progression dans un autre terminal avec :

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Le magasin d’événements en mémoire est perdu à l’arrêt du serveur. L’exemple ne reprend pas un client après le redémarrage d’un processus.

### 2. Explorer et étendre

- **Explorer les exemples**: Consultez ce [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Rejoindre la communauté**: Participez aux discussions sur MCP sur GitHub
- **Expérimenter**: Commencez par un outil simple, puis ajoutez des notifications de progression, la sollicitation et la coordination multi-agents

Cela montre comment MCP permet des comportements d’agent intelligents tout en conservant la simplicité des outils.

Dans l’ensemble, la spécification du protocole MCP évolue rapidement ; il est conseillé au lecteur de consulter le site Web de la documentation officielle pour connaître les mises à jour les plus récentes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->