# Fehlerbehebung, Risikotabelle und Fallstricke

## Fehlerbehebung bei 400-Fehlern

| Fehler | Lösung |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Die Tool-Definition verwendet das alte verschachtelte Chat-Completions-Format | Abflachen von `{"type": "function", "function": {"name": ...}}` zu `{"type": "function", "name": ..., "parameters": ...}` — Name, Beschreibung und Parameter gehören auf die oberste Ebene |
| `unknown_parameter: input[N].tool_calls` | Mehrstufige Tool-Ergebnisse verwenden das alte Chat-Completions-Format | Ersetzen `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` durch `response.output` Elemente + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` Tool fehlt `required` Array | Wenn `strict: true`, müssen alle Eigenschaften in `required` aufgeführt sein und `additionalProperties: false` muss gesetzt sein |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` Tool fehlt `additionalProperties: false` | Hinzufügen `"additionalProperties": false` zum Parameterobjekt |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-Shot-Beispiel function_call ID hat das falsche Präfix | Funktionsaufruf-IDs müssen beginnen mit `fc_` (z. B. `fc_example1`), nicht mit `call_` |
| `missing_required_parameter: text.format.name` | Hinzufügen `"name"` Schlüssel zum Format-Dict (z. B. `"name": "Output"`) |
| `invalid_type: text.format` | Sicherstellen, dass `text.format` ein Dict ist mit `type`, `name`, `strict`, `schema` Schlüsseln — kein String |
| `invalid input content type` | Verwenden `input_text`/`output_text` Content-Typen statt Chat `text` |
| `invalid input content type` (Bild) | Bildinhalte verwenden weiterhin `"type": "image_url"` | Ändern zu `"type": "input_image"` |
| `Expected object, got string` bei `image_url` | `image_url` ist weiterhin ein verschachteltes Objekt `{"url": "..."}` | Abflachen zu einem einfachen String: `"image_url": "https://..."` oder `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` für `max_output_tokens` | Minimum ist **16** bei Azure OpenAI. Für Tests 50+ und für die Produktion 1000+ verwenden. |
| `429 Too Many Requests` während des Streamings | Ratenbegrenzung. Streaming in `try/except`einschließen, Fehler-JSON an das Frontend ausgeben und Backoff implementieren/Wiederholung. |
| `KeyError: 'innererror'` bei einem Content-Filter-Fehler | Die Struktur des Content-Filter-Fehlertexts hat sich in der Responses API geändert | Chat Completions verwendete `error.body["innererror"]["content_filter_result"]`; die Responses API verwendet `error.body["content_filters"][0]["content_filter_results"]` (im Plural, innerhalb eines Arrays). Alle `innererror` Zugriffe umschreiben. |

---

## Risikotabelle zur Migration

| Symptom | Wahrscheinlicher Fehler | Lösung |
|---------|---------------|-----|
| Leere `output_text` / abgeschnittene Antwort | `max_output_tokens` zu niedrig für Reasoning-Modelle | Festlegen auf `max_output_tokens=1000` oder höher — Reasoning-Tokens zählen zum Limit |
| `400 invalid_type: text.format` | String `response_format` übergeben statt `text.format` Dict | Verwenden `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` bei `/openai/v1/responses` | Falsches `base_url` — fehlendes `/openai/v1/` Suffix | Sicherstellen, dass `base_url=f"{endpoint}/openai/v1/"` (mit abschließendem Schrägstrich) |
| `401 Unauthorized` nach dem Wechsel zu `OpenAI()` | `api_key` nicht gesetzt oder Token-Provider nicht korrekt übergeben | Für EntraID: `api_key=token_provider` (das aufrufbare Objekt). Für API-Schlüssel: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modell gibt zurück `deployment not found` | `model` Parameter stimmt nicht mit dem Azure-Bereitstellungsnamen überein | Verwenden `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — dies ist der Bereitstellungsname, nicht der Modellname |
| `json.loads(resp.output_text)` löst aus `JSONDecodeError` | Schema wird nicht erzwungen oder Modell unterstützt kein striktes JSON | Sicherstellen, dass `"strict": True` im Schema vorhanden ist, und prüfen, ob das Modell strukturierte Ausgaben unterstützt |
| Streaming liefert keine `delta` Ereignisse | Falschen Ereignistyp geprüft | Filtern nach `event.type == "response.output_text.delta"`, nicht nach Chat- `chat.completion.chunk` |
| `400` Fehler bei Bildeingabe nach der Migration | Bild-Content-Typ nicht aktualisiert | Ändern `"type": "image_url"` → `"type": "input_image"` und abflachen zu `"image_url": {"url": "..."}` → `"image_url": "..."` (einem einfachen String) |
| Tool-Aufrufe laufen in einer Endlosschleife | Tool-Ergebnis in der Folgeanfrage fehlt `input` | Nach der Ausführung eines Tools ein `{"type": "function_call_output", "call_id": ..., "output": ...}` Element an `input` in der nächsten Anfrage anhängen |
| `temperature` Fehler mit GPT-5 oder o-series | Expliziter `temperature` Wert ungleich 1 | Entfernen `temperature` oder festlegen auf `1` für GPT-5- und o-series-Modelle (o1, o3-mini, o3, o4-mini) |
| `top_p` Fehler mit o-series | `top_p` nicht unterstützt | Entfernen `top_p` bei Verwendung von o-series-Modellen |
| `max_completion_tokens` nicht erkannt | Azure-spezifischer Parameter wird verwendet | Ersetzen `max_completion_tokens` durch `max_output_tokens`. Für o-series auf 4096+ setzen (Reasoning-Tokens zählen zum Limit). |
| Leere/abgeschnittene Ausgabe von o-series | `max_output_tokens` zu niedrig | o-series verwendet intern Reasoning-Tokens. Festlegen auf `max_output_tokens=4096` oder höher — nicht 500–1000. |
| `400 integer_below_min_value` für `max_output_tokens` | Wert unter 16 | Azure OpenAI erzwingt `max_output_tokens >= 16`. Für Smoke-Tests 50+ und für die Produktion 1000+ verwenden. |
| `429 Too Many Requests` mitten im Stream | Ratenbegrenzung durch Azure OpenAI | Der Stream bricht ohne Fehlerbehandlung stillschweigend ab. Immer `async for event in await coroutine:` in `try/except` einschließen und `{"error": str(e)}` an das Frontend ausgeben. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Falscher Mandant oder nicht angemeldet | Explizit übergeben. Lokal `tenant_id=os.getenv("AZURE_TENANT_ID")` ausführen. `azd auth login --tenant <tenant-id>` mit GitHub Models |
| `404 Not Found` GitHub Models unterstützt die Responses API nicht (`models.github.ai`) | Den Codepfad für GitHub Models vollständig entfernen. Azure OpenAI, OpenAI oder einen kompatiblen lokalen Endpunkt verwenden | z. B. Ollama mit Responses-Unterstützung (MAF). |
| verwendet weiterhin Chat Completions `OpenAIChatCompletionClient` Verwendung des veralteten MAF-Clients ab Version 1.0.0 | In MAF 1.0.0+ | verwendet standardmäßig die Responses API. Ersetzen `OpenAIChatClient` durch `OpenAIChatCompletionClient` . Für Versionen vor 1.0.0 auf `OpenAIChatClient`aktualisieren `agent-framework-openai>=1.0.0`. |
| LangChain-Agent gibt leere Antwort zurück oder schlägt bei Tool-Aufrufen fehl | `ChatOpenAI` verwendet nicht die Responses API | Hinzufügen `use_responses_api=True` zu `ChatOpenAI(...)`. Außerdem ändern `.content` → `.text` bei Antwortnachrichten. |
| `KeyError: 'innererror'` im Handler für Content-Filter-Fehler | Die Struktur des Fehlertexts hat sich in der Responses API geändert | Umschreiben `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Der `innererror` Wrapper ist weggefallen; Details zum Content-Filter befinden sich jetzt in einem Array der obersten Ebene mit `content_filters` im Plural `content_filter_results` (innerhalb jedes Eintrags.) Roher HTTP-Aufruf an |
| gibt 404 zurück `/openai/deployments/.../chat/completions` Alter REST-Endpunkt für Chat Completions | URL umschreiben zu | . Request-Body ändern: `/openai/v1/responses`, hinzufügen `messages` → `input`, entfernen `max_output_tokens` + `store: false`Query-Parameter. Antwortverarbeitung ändern: `api-version` Hinweis: `choices[0].message.content` → `output[0].content[0].text` (ist eine praktische SDK-Eigenschaft, die im rohen REST-JSON nicht enthalten ist `output_text` Fallstricke). |

---

## Wenn du zuvor Chat Completions für den Konversationszustand verwendet hast, verwalte den Zustand mit Responses ausdrücklich selbst.

1. Bevorzugen
2. gegenüber dem veralteten `max_output_tokens` Bei der Migration zu `max_tokens`.
3. sicherstellen, dass `gpt-5`nicht angegeben oder auf `temperature` gesetzt ist `1`.
4. Chat `content[].type: "text"` durch Responses ersetzen `content[].type: "input_text"` für User-/und System-Eingaben.
5. Für `text.format`ein geeignetes Dict bereitstellen (z. B. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), keinen einfachen String.
6. Der `seed` Parameter wird von Responses nicht unterstützt; aus Anfragen entfernen.
7. **Reasoning**: Nur aufnehmen `reasoning` wenn der ursprüngliche Code ihn bereits verwendet hat. Nicht hinzufügen `reasoning` zu API-Aufrufen, in denen er zuvor nicht verwendet wurde — viele Modelle ohne Reasoning unterstützen diesen Parameter nicht.
8. **`max_output_tokens` Dimensionierung**: Für Reasoning-Modelle (GPT-5-mini, GPT-5, o-series)verwenden `max_output_tokens=4096` oder höher — nicht 50–1000. Das Modell verwendet intern Reasoning-Tokens, bevor es sichtbare Ausgaben erzeugt; zu niedrige Limits führen zu abgeschnittenen oder leeren Antworten.
9. **o-series `max_completion_tokens`**: Wenn der ursprüngliche Code `max_completion_tokens` (Azure-spezifisch für o-series)verwendet hat, ersetzen durch `max_output_tokens`. Die Responses API akzeptiert `max_completion_tokens`.
10. **o-series `reasoning_effort`**: Wenn der ursprüngliche Code `reasoning_effort` (low/medium/high)verwendet, migrieren zu `reasoning={"effort": "<value>"}` im API-Aufruf der Responses API.
11. **Verzögerung beim o-series-Streaming**: o-series-Modelle führen internes Reasoning aus, bevor sie eine Ausgabe erzeugen. Beim Streaming ist mit einer längeren Verzögerung vor dem ersten `response.output_text.delta` Ereignis zu rechnen. Das ist normal — das Modell führt Reasoning aus und hängt nicht.
9. **`_azure_ad_token_provider` ist weggefallen**: `AsyncOpenAI` / `OpenAI` haben kein `_azure_ad_token_provider` Attribut. Tests oder Code, die auf dieses Attribut zugreifen, schlagen mit `AttributeError`fehl. Der Token-Provider wird übergeben als `api_key` und lässt sich am Clientobjekt nicht abfragen.
10. **Snapshot- / Golden-Dateien**: Wenn die Testsuite Snapshot-Tests verwendet, müssen **alle** Snapshot-Dateien mit Chat-Completions-Streaming-Strukturen (`choices[0]`, `content_filter_results`, `function_call`usw.) auf die neue Responses-Struktur aktualisiert werden. Das wird leicht übersehen und führt zu fehlgeschlagenen Snapshot-Prüfungen.
11. **Monkeypatch-Pfad für Mocks**: Das Monkeypatch-Ziel ändert sich von `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (oder `Responses.create` bei synchroner Ausführung). Die Verwendung des alten Pfads bewirkt stillschweigend nichts — der Mock fängt Aufrufe nicht ab und Tests greifen auf die echte API zu oder schlagen fehl.
12. **`input` nicht `messages`**: Mock-Funktionen müssen `kwargs.get("input")` lesen, nicht `kwargs.get("messages")`. Die Responses API verwendet `input` für den Konversationsverlauf.
13. **Benennung von Umgebungsvariablen**: Das Azure Identity SDK verwendet `AZURE_CLIENT_ID` (nicht `AZURE_OPENAI_CLIENT_ID`) für `ManagedIdentityCredential(client_id=...)`. In Tests umbenennen, `.env` Dateien, App-Einstellungen und Bicep/Infrastruktur.
14. **`max_output_tokens` Das Minimum ist 16**: Azure OpenAI lehnt Werte unter 16 mit `400 integer_below_min_value`ab. Verwenden `50` für Smoke-Tests, `1000`+ für die Produktion. Das alte `max_tokens` hatte kein solches Minimum.
15. **`tenant_id` für `AzureDeveloperCliCredential`**: Wenn sich die Azure-OpenAI-Ressource in einem anderen Mandanten befindet, musst du **unbedingt** explizit übergeben — `tenant_id` . Andernfalls verwendet die Anmeldeinformation stillschweigend den falschen Mandanten und gibt `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`zurück `401`.
16. **Ratenbegrenzungen zeigen sich beim Streaming anders**: Bei Chat Completions verhinderte ein 429-Fehler in der Regel den Start des Streams. Beim Streaming mit der Responses API kann ein 429-Fehler **mitten im Stream** auftreten — der asynchrone Iterator löst eine Ausnahme aus. Die Streaming-Schleife immer in `try/except` einschließen und eine Fehler-JSON-Zeile ausgeben, damit das Frontend den Fehler ordnungsgemäß behandeln kann.
17. **Fehlerbehandlung beim Streaming ist für Web-Apps zwingend erforderlich**: Das Muster `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ist entscheidend. Ohne es bricht der SSE-/JSONL-Stream bei jedem serverseitigen Fehler stillschweigend ab und das Frontend hängt.
18. **Tool-Definitionen müssen ein flaches Format verwenden**: Die Responses API erwartet `{"type": "function", "name": ..., "parameters": ...}` — nicht das verschachtelte Chat-Completions-Format `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Dies ist der häufigste Migrationsfehler bei Code für Funktionsaufrufe.
19. **`pydantic_function_tool()` ist nicht kompatibel**: Der `openai.pydantic_function_tool()` Helper erzeugt weiterhin das alte verschachtelte Format. Nicht mit `responses.create()`verwenden. Tool-Schemas manuell definieren oder die Ausgabe abflachen.
20. **Tool-Ergebnisse verwenden `function_call_output`, nicht `role: tool`**: Füge nach der Ausführung eines Tools `{"type": "function_call_output", "call_id": ..., "output": ...}` – nicht `{"role": "tool", "tool_call_id": ..., "content": ...}`hinzu, sondern `messages.extend(response.output)` – kein manuelles `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` erfordert `required` + `additionalProperties: false`**: Bei Verwendung von `strict: true` für ein Tool muss jede Eigenschaft im `required` Array aufgeführt sein und `additionalProperties` muss `false`. Fehlt eines davon, wird ein 400-Fehler ausgegeben.
22. **Funktionsaufruf-IDs haben bestimmte Präfixe**: Wenn du Few-Shot-Beispiele `function_call` Elemente in `input`muss das `id` Feld mit `fc_` und das `call_id` Feld mit `call_` (z. B. `"id": "fc_example1", "call_id": "call_example1"`). Die Verwendung des alten Chat-Completions- `call_` Präfix für `id` wird zurückgewiesen.
23. **GitHub Models unterstützt die Responses API nicht**: Wenn die App einen Codepfad für GitHub Models hat, der (`base_url` auf `models.github.ai` oder `models.inference.ai.azure.com`)verweist, entferne ihn vollständig. Es gibt keinen Migrationspfad – wechsle zu Azure OpenAI, OpenAI oder einem kompatiblen lokalen Endpunkt.
24. **Die Struktur des Inhaltsfilter-Fehlertexts hat sich geändert**: Fehler bei Chat Completions verwendeten `error.body["innererror"]["content_filter_result"]` (im Singular). Fehler bei der Responses API verwenden `error.body["content_filters"][0]["content_filter_results"]` (den Plural, innerhalb eines Arrays). Der `innererror` Schlüssel existiert nicht mehr. Code, der direkt auf `innererror` zugreift, löst zur Laufzeit einen `KeyError` aus – das lässt sich bei der Migration leicht übersehen, da es nur auffällt, wenn der Inhaltsfilter tatsächlich ausgelöst wird. Suche während der Migration immer nach `innererror` .
25. **Direkte HTTP-Aufrufe erfordern eine Anpassung von URL und Body**: Apps, die Azure OpenAI REST direkt aufrufen (über `requests`, `httpx`, `aiohttp`) mit `/openai/deployments/{name}/chat/completions?api-version=...` müssen zu `/openai/v1/responses`wechseln. Der Request-Body verwendet `input` anstelle von `messages`erfordert `max_output_tokens` und `store`, und der `api-version` Abfrageparameter entfällt. Der Text im Antwort-Body steht unter `output[0].content[0].text` — **und nicht unter** `output_text`, einer SDK-Komforteigenschaft, die im rohen REST-JSON nicht vorhanden ist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->