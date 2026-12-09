# Construire des systèmes de communication agent-à-agent avec MCP

> Cet exemple utilise le SDK MCP Python 2.3.0 pour illustrer Streamable HTTP, les mises à jour de progression, la sollicitation humaine et un magasin d’événements en mémoire. Il ne conserve pas les sessions client après le redémarrage du processus. L’échantillonnage initié par le serveur n’est pas utilisé ; connectez directement un fournisseur de modèle lorsque le serveur a besoin de contenu généré par un modèle.

MCP fournit aux hôtes un moyen standard de se connecter aux outils et aux données. Cet exemple porte sur les modèles actuels du SDK pour HTTP diffusible, les notifications de progression et l’élicitation. Pour obtenir les recommandations actuelles sur l’intégration d’Agent Framework, consultez le [guide de migration du SDK MCP 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Le client autonome utilise `ClientSession` pour illustrer directement les callbacks de progression et d’élicitation au niveau du protocole. Cela diffère de l’injection d’une session de bas niveau dans un outil MCP d’Agent Framework ; pour les outils MCP gérés par le framework, utilisez le cycle de vie de haut niveau `mcp.Client` décrit dans le guide de migration.

## La méprise Agent/Outil

À mesure que davantage de développeurs explorent des outils avec des comportements agentiques (fonctionnant sur de longues périodes, pouvant nécessiter des entrées supplémentaires en cours d'exécution, etc.), une idée fausse courante est que MCP est inadéquat principalement parce que les premiers exemples d'outils primitifs se concentraient sur des modèles simples de requête-réponse.

Les outils MCP peuvent prendre en charge un comportement d’agent de longue durée lorsque l’hôte et le serveur implémentent les fonctionnalités de protocole pertinentes :

- **Diffusion en continu et résultats partiels** : mises à jour de la progression en temps réel pendant l’exécution
- **Relecture des événements** : un serveur peut fournir un magasin d’événements pour les flux de reconnexion pris en charge ; le magasin de cet exemple est en mémoire et n’est pas persistant.
- **Persistance** : les ressources persistantes peuvent conserver l’état des tâches après le redémarrage du serveur lorsqu’elles reposent sur un stockage durable.
- **Plusieurs tours** : la sollicitation permet à un serveur de demander une intervention humaine. Pour le contenu généré par un modèle, appelez directement un fournisseur au lieu de démarrer de nouvelles intégrations d’échantillonnage initiées par le serveur.

Ces fonctionnalités peuvent être combinées pour permettre des applications agentiques complexes et multi-agents, toutes déployées sur le protocole MCP.

Pour référence, nous désignerons un agent comme un « outil » disponible sur un serveur MCP. Cela implique l'existence d'une application hôte qui implémente un client MCP établissant une session avec le serveur MCP et pouvant appeler l'agent.

## Qu'est-ce qui rend un outil MCP « agentique » ?

Avant de plonger dans l'implémentation, établissons quelles capacités d'infrastructure sont nécessaires pour supporter des agents long-terme.

> Nous définirons un agent comme une entité pouvant fonctionner de manière autonome sur de longues périodes, capable de gérer des tâches complexes nécessitant potentiellement plusieurs interactions ou ajustements basés sur des retours en temps réel.

### 1. Streaming & Résultats Partiels

Les modèles traditionnels requête-réponse ne fonctionnent pas pour des tâches longues. Les agents doivent fournir :

- Mises à jour de progression en temps réel
- Résultats intermédiaires

**Support MCP** : Les notifications de mise à jour de ressources permettent de diffuser des résultats partiels, bien que cela nécessite une conception soignée pour éviter les conflits avec le modèle requête/réponse 1:1 de JSON-RPC.

| Fonctionnalité             | Cas d'usage                                                                                                                                                                    | Support MCP                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Mises à jour en temps réel | L'utilisateur demande une tâche de migration de code. L'agent diffuse la progression : "10 % - Analyse des dépendances... 25 % - Conversion des fichiers TypeScript... 50 % - Mise à jour des imports..." | ✅ Notifications de progression                                                            |
| Résultats partiels        | La tâche « Générer un livre » diffuse des résultats partiels, ex. : 1) Plan de l'arc narratif, 2) Liste des chapitres, 3) Chaque chapitre au fur et à mesure de sa complétion. L'hôte peut inspecter, annuler ou rediriger à tout moment. | ✅ Les notifications peuvent être « étendues » pour inclure des résultats partiels voir propositions PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 1 :</strong> Ce diagramme illustre comment un agent MCP diffuse des mises à jour en temps réel de progression et des résultats partiels à l'application hôte lors d'une tâche longue, permettant à l'utilisateur de suivre l'exécution en temps réel.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Application Hôte<br/>(Client MCP)
    participant Server as Serveur MCP<br/>(Outil Agent)

    User->>Host: Démarrer une tâche longue
    Host->>Server: Appeler agent_tool()

    loop Mises à jour de progression
        Server-->>Host: Progression + résultats partiels
        Host-->>User: Flux de mises à jour
    end

    Server-->>Host: ✅ Résultat final
    Host-->>User: Terminé
```

### 2. Résumabilité

Les agents doivent gérer gracieusement les interruptions réseau :

- Se reconnecter après une déconnexion (client)
- Continuer depuis le point d'interruption (redélivrance des messages)

**Prise en charge de MCP** : HTTP diffusable peut rejouer les événements stockés lorsque le serveur fournit un magasin d’événements. Le `SimpleEventStore` de ce dépôt est en mémoire, donc son contenu est perdu à l’arrêt du serveur. Les exemples de client SDK 2.x présentés ici couvrent les connexions actives ; ils ne conservent pas les ID de session client et ne reprennent pas un processus client après son redémarrage.

| Fonctionnalité      | Cas d’utilisation                                                                                                                                                   | Prise en charge MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Relecture des événements | Un client se reconnecte alors que le serveur est toujours en cours d’exécution et demande les événements après un ID d’événement stocké. | ✅ Streamable HTTP peut rejouer les événements lorsqu’un magasin d’événements est configuré ; cet exemple utilise un stockage en mémoire. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 2 :</strong> Ce diagramme montre le modèle de rejeu des événements côté serveur. Le magasin en mémoire de l’exemple ne survit pas au redémarrage du serveur, et son client ne conserve pas l’état de la session.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Application hôte<br/>(Client MCP)
    participant Server as Serveur MCP<br/>(Outil Agent)
    participant Store as Stockage d'événements

    User->>Host: Démarrer la tâche
    Host->>Server: Appeler l'outil [session : abc123]
    Server->>Store: Enregistrer les événements

    Note over Host,Server: 💥 Connexion perdue

    Host->>Server: Reconnexion [session : abc123]
    Store-->>Server: Rejouer les événements
    Server-->>Host: Se mettre à jour + continuer
    Host-->>User: ✅ Terminé
```

### 3. Durabilité

Les agents de longue durée ont besoin d'un état persistant :

- Les résultats survivent aux redémarrages du serveur
- Le statut peut être récupéré de manière asynchrone
- Suivi de progression à travers les sessions

**Support MCP** : MCP supporte désormais un type de retour de lien vers une ressource pour les appels d'outil. Aujourd'hui, un schéma possible est de concevoir un outil qui crée une ressource et retourne immédiatement un lien vers cette ressource. L'outil peut continuer à traiter la tâche en arrière-plan et mettre à jour la ressource. Le client peut alors interroger périodiquement l'état de la ressource pour obtenir des résultats partiels ou complets (selon les mises à jour fournies par le serveur) ou s'abonner à la ressource pour recevoir des notifications.

Une limitation ici est que le sondage des ressources ou l’abonnement aux mises à jour peut consommer des ressources avec des implications à grande échelle. Une proposition communautaire ouverte (y compris #992) explore la possibilité d'inclure des webhooks ou déclencheurs que le serveur pourrait appeler pour notifier le client/application hôte des mises à jour.

| Fonctionnalité | Cas d'usage                                                                                                                               | Support MCP                                                        |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durabilité    | Le serveur plante durant une tâche de migration de données. Les résultats et la progression survivent au redémarrage, le client peut vérifier le statut et continuer depuis la ressource persistante. | ✅ Liens ressources avec stockage persistant et notifications de statut |

Aujourd'hui, un schéma courant est un outil qui crée une ressource et retourne immédiatement un lien vers elle. L'outil peut en arrière-plan traiter la tâche, émettre des notifications servant de mises à jour de progression ou inclure des résultats partiels, et mettre à jour le contenu de la ressource selon les besoins.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 3 :</strong> Ce diagramme montre comment les agents MCP utilisent des ressources persistantes et des notifications de statut pour garantir que les tâches longues survivent aux redémarrages du serveur, permettant aux clients de vérifier la progression et de récupérer les résultats même après des pannes.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Application Hôte<br/>(Client MCP)
    participant Server as Serveur MCP<br/>(Outil Agent)
    participant DB as Stockage Persistant

    User->>Host: Démarrer la tâche
    Host->>Server: Appeler l’outil
    Server->>DB: Créer ressource + mises à jour
    Server-->>Host: 🔗 Lien de ressource

    Note over Server: 💥 Redémarrage du serveur

    User->>Host: Vérifier le statut
    Host->>Server: Obtenir la ressource
    Server->>DB: Charger l’état
    Server-->>Host: Progrès actuel
    Server->>DB: Terminer + notifier
    Host-->>User: ✅ Terminé
```

### 4. Interactions Multi-Tours

Les agents ont souvent besoin d'entrées supplémentaires en cours d'exécution :

- Clarifications ou approbations humaines
- Assistance IA pour des décisions complexes
- Ajustement dynamique des paramètres

**Prise en charge de MCP** : l’élicitation prend en charge la saisie humaine. Le guide de migration d’Agent Framework déconseille les nouvelles intégrations d’échantillonnage initiées par le serveur ; appelez directement le fournisseur de modèles depuis le serveur lorsque du contenu généré par l’IA est nécessaire.

| Fonctionnalité          | Cas d’utilisation                                                                                                                            | Prise en charge MCP                                    |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interactions à plusieurs tours | L’agent de réservation de voyage demande à l’utilisateur de confirmer le prix avant de finaliser la transaction de réservation. | ✅ Sollicitation d’une saisie humaine |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 4 :</strong> Ce diagramme montre comment un serveur MCP peut demander une intervention humaine en cours d’exécution ; les appels au modèle restent de la responsabilité de l’application/du fournisseur.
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

## Implémenter des agents long-terme sur MCP - Vue d'ensemble du code

Cet exemple utilise le SDK Python MCP 2.3.0 avec Streamable HTTP. Il montre les notifications de progression et l’élicitation ; le serveur inclut également un magasin d’événements en mémoire pour illustrer le rejeu des événements. Le client interactif ne persiste pas les identifiants de session et ne reprend pas après un redémarrage du processus.

Plus précisément, nous implémentons un serveur avec deux agents principaux :

- **Agent de voyage** - Simule un service de réservation de voyages avec confirmation des prix via élicitation
- **Agent de recherche** - Simule un flux de recherche et indique qu'il n'interroge ni sources ni modèle

Les deux outils présentent des mises à jour de progression. L’outil de voyage demande également une confirmation humaine par le biais de la sollicitation. L’outil de recherche évite intentionnellement l’échantillonnage initié par le serveur ; les serveurs de production doivent appeler directement leur fournisseur de modèle.

### Concepts clés d'implémentation

Les sections suivantes montrent l’implémentation côté serveur des agents et la gestion côté client hôte pour chaque fonctionnalité :

#### Streaming & Mises à jour de progression - Statut de tâche temps réel

Le streaming permet aux agents de fournir des mises à jour en temps réel de progression durant les tâches longues, tenant les utilisateurs informés du statut de la tâche et des résultats intermédiaires.

**Implémentation serveur (l’agent envoie des notifications de progression) :**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implémentation client (l’hôte reçoit les mises à jour de progression) :**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Élucidation - Demander une entrée utilisateur

L’élucidation permet aux agents de demander une entrée utilisateur en cours d’exécution. Ceci est essentiel pour confirmations, clarifications ou approbations pendant des tâches longues.

**Implémentation serveur (l'agent demande confirmation) :**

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

**Implémentation client (l'hôte fournit un callback d'élucidation) :**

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

#### Appels de modèles

L’outil de recherche de cet exemple est une démonstration de protocole, et non un chercheur en IA : il simule une progression et indique explicitement qu’il n’a interrogé ni sources ni modèle. Lorsqu’un serveur a besoin de contenu généré par un modèle, appelez directement le fournisseur qui lui est configuré. Le guide de migration actuel d’Agent Framework déconseille les nouvelles intégrations d’échantillonnage MCP initiées par le serveur.

#### Relecture des événements avec un magasin d’événements

Le serveur transmet un `EventStore` à `MCPServer.streamable_http_app` afin que le transport puisse rejouer les événements stockés. `SimpleEventStore` est en mémoire et ne dure que le temps de vie du processus serveur. Les clients du SDK 2.x de cet exemple ne conservent pas les ID de session et ne reprennent pas après le redémarrage d’un processus client.

**Implémentation de l’Event Store (serveur conserve l’état de session) :**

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

L’application hôte peut se reconnecter et demander une relecture lorsqu’elle conserve l’état de transport requis. Cet exemple n’implémente volontairement pas la persistance de l’état côté client ; les applications de production doivent utiliser le cycle de vie actuel du SDK et un magasin de tâches durable plutôt que de reprendre un ancien modèle reposant sur un fichier de jeton.

### Organisation du code

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 5 :</strong> Architecture du système d’agents basé sur MCP
</div>

```mermaid
graph LR
    User([Utilisateur]) -->|"Tâche"| Host["Hôte<br/>(Client MCP)"]
    Host -->|lister les outils| Server[Serveur MCP]
    Server -->|Expose| AgentsTools[Agents comme Outils]
    AgentsTools -->|Tâche| AgentA[Agent de Voyage]
    AgentsTools -->|Tâche| AgentB[Agent de Recherche]

    Host -->|Surveille| StateUpdates[Progrès & Mises à jour d’État]
    Server -->|Publie| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Fichiers clés :**

- **`server/server.py`** - Serveur MCP avec confirmation de voyage, recherche simulée, mises à jour de progression et stockage facultatif des événements
- **`client/client.py`** - Client interactif du SDK MCP 2.x avec les API actuelles Streamable HTTP, de progression et de sollicitation
- **`client/long_running_client.py`** - Démonstration non interactive des notifications de progression
- **`server/event_store.py`** - Implémentations de stockage d’événements en mémoire et SQLite

## Extension vers la communication multi-agent sur MCP

L’implémentation ci-dessus peut être étendue aux systèmes multi-agents en enrichissant l’intelligence et la portée de l’application hôte :

- **Décomposition intelligente des tâches** : L’hôte analyse les requêtes utilisateurs complexes et les décompose en sous-tâches pour différents agents spécialisés
- **Coordination multi-serveurs** : L’hôte maintient des connexions à plusieurs serveurs MCP, chacun exposant différentes capacités d’agents
- **Gestion d’état de tâches** : L’hôte suit la progression à travers plusieurs tâches agents concurrentes, gérant dépendances et séquençage
- **Résilience & Reprises** : L’hôte gère les échecs, implémente une logique de réessai, et redirige les tâches quand des agents deviennent indisponibles
- **Synthèse de résultats** : L’hôte combine les sorties de multiples agents en résultats finaux cohérents

L’hôte évolue d’un simple client à un orchestrateur intelligent, coordonnant les capacités distribuées des agents tout en conservant la même base du protocole MCP.

## Conclusion

Les outils MCP peuvent exposer la progression et demander des informations à l’utilisateur sans prendre en charge les responsabilités de l’hôte en matière de fournisseur de modèles. Maintenez un état client/serveur explicite et utilisez un stockage durable lorsqu’une tâche doit survivre aux redémarrages du processus.

## Pour commencer

Prêt à construire votre propre système agent2agent ? Suivez ces étapes :

### 1. Lancer la démo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Commandes disponibles en mode interactif :**

- `travel_agent` - Réserver un voyage avec confirmation du prix via élicitation
- `research_agent` - Simuler un flux de recherche (aucune source ni aucun modèle n’est interrogé)
- `list` - Afficher tous les outils disponibles
- `help` - Afficher l’aide détaillée des commandes
- `quit` - Quitter le client

Exécutez la courte démonstration de progression dans un autre terminal avec :

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Le magasin d’événements en mémoire est perdu lorsque le serveur s’arrête. L’exemple ne reprend pas un client après le redémarrage d’un processus.

### 2. Explorer et étendre

- **Explorez les exemples** : Découvrez [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Rejoignez la communauté** : Participez aux discussions sur MCP sur GitHub
- **Expérimentez** : Commencez par un outil simple, puis ajoutez des notifications de progression, de l’élicitation et de la coordination multi-agents

Ceci démontre comment MCP permet des comportements intelligents d’agents tout en maintenant la simplicité d’outils.

Globalement, la spécification du protocole MCP évolue rapidement ; le lecteur est invité à consulter le site officiel de documentation pour les mises à jour les plus récentes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->