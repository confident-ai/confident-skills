---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/ai-connections.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-ai-connections
description: >
  Use AI connections in the Confident AI web app to let Confident AI call an
  AI application over the network: create a connection, set what each request
  sends and how it is authenticated, say where the output is in the response,
  and test it with a ping. TRIGGER when the user asks how to use the AI
  connections page or an AI connection's editor in Confident AI, how to
  connect their AI app for no-code evaluation, how to set a connection's
  payload, headers, authentication or output parsing, what a control on those
  pages means, or why a ping fails. DO NOT TRIGGER to change the user's code,
  send traces or set up evals; other Confident AI skills cover those.
license: Apache-2.0
metadata:
  author: Confident AI
  version: "1.0.0"
  category: platform
  tags: "confident-ai, web-app, ai-connections"
  compatibility: "Describes the Confident AI web app. A coding agent can explain these steps but cannot press the buttons; the user does that in the app."
  ask: "Show me how to use the AI connections page in Confident AI."
  covers: "surface:ai-connections, surface:ai-connection"
  generated: "Rendered from the Confident AI web app's own description of its pages. Do not edit by hand."
---

<!-- GENERATED FILE. Do not edit it, here or in confident-skills. Source is packages/shared/src/semantic-layer/semantics/ai-connections.ts in confident-cloud. Render it again with pnpm --filter @confident/backend semantic-layer:generate -->

# Confident AI: AI connections

An AI connection is how Confident AI reaches an AI app: an endpoint, what to send it, how to authenticate, and where the app's output is in what comes back. Evaluations that run from the app, with no code, call the AI app through one.

Everything here happens in the Confident AI web app. Name each control exactly as written, in the order the user will meet it, and say where it is. An agent cannot press these for the user: explain a step, then wait for them.

## When this applies

- Connecting the AI app so evaluations can call it.
- Finding, duplicating or deleting a connection.
- Changing what a connection sends or how its response is read.
- Setting how requests to the AI app are authenticated.
- Testing whether a connection works.

## Steps

### 1. Open the page

- **Test**, in the side nav: Testing before release: test runs, datasets and CI/CD; regressions, experiments and the arena to compare; and the resources tests draw on, which are prompts, AI connections, voice connections, the knowledge base, personas, journeys, MCP servers and the toolbox.

AI connections is in the side nav under Test, among its resources.

### 2. Create a connection

- **New AI Connection** (button): Opens the Add New Connection dialog, to name a connection and choose how Confident AI reaches the app.
- **Connection type** (choice in Add New Connection dialog): How Confident AI reaches your app. You can change this later. Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Name** (input in Add New Connection dialog): Give your endpoint a name to identify it. This must be unique within your project.
- **Create** (button in Add New Connection dialog): Creates the connection and opens its editor, where the request is set up and tested.

Creating a connection opens its editor. The endpoint field, Ping and the tabs described next are all there.

### 3. Let AI fill it in, if you have a curl command or API docs

- **Set up with AI** (button): Opens the Set up with AI drawer, which fills the connection's fields from a curl command, API docs or a description. It reads Resume setup while suggested changes are waiting for review. Shows only for a project's connections. Also reads: Resume setup.

What it suggests is a draft. Nothing changes until the suggestions are saved.

### 4. Set what each request sends

- **Editor** (code editor in Body tab › Payload): The Python function that builds the request payload from the golden, the prompts and the hyperparameters. Shows in Code mode. Its import and signature lines cannot be edited, and code with an error cannot be saved.
- **Add** (button in Headers tab › Custom endpoint headers)
- **Add** (button in Params tab › Query parameters)

The Body tab holds the payload, the Headers tab the headers and the Params tab the query parameters. Each section has its own Save.

### 5. Authenticate, if the endpoint needs it

- **Authentication Type** (dropdown in Authentication tab › Authentication): Inline: credentials are stored with this AI connection. Key Vault: only secret names are stored, and the values are read from your Azure Key Vault on every request. Choices: Auth0, Azure AD, OAuth2 Client Credentials, Custom Token Request, AWS Signature V4, HMAC.

The fields under it change with the type chosen. A fixed API key can go in the Headers tab instead.

### 6. Say where the output is in the response

- **JSON Key** (input in Output Parsing tab › Actual output parsing › JSON Key Path tab): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Save** (button in Output Parsing tab › Actual output parsing)

The Output Parsing tab has one section per thing read from the response. Actual output is the one an evaluation needs. The rest, such as retrieval context and tools called, are for metrics that use them.

### 7. Test it

- **Ping** (button): Saves the endpoint if it has changed, sends the test golden to the app and shows what came back in the Response, Parsing Status and Request tabs below. It is turned off until the endpoint is valid, except for Agent Handler connections.
- **Parsed / Raw** (selector in Response tab): Switches the Response tab between the parsed response and the raw response as the app sent it. Shows only when the ping kept a raw response, and goes back to Parsed on every new ping. Choices: Parsed, Raw.

A ping sends a test golden to the endpoint. The Response tab shows what came back and the Parsing Status tab shows what was read from it.

### 8. Tune how it is called

- **Timeout** (input in Throttling tab › Request Timeout): How many seconds to wait for the app's response before the request times out. At least 1. Saved with Save.
- **Max Concurrent Requests** (input in Throttling tab › Max Concurrency): How many requests are sent to this connection in parallel during an evaluation. At least 1. Saved with Save.
- **Max Retries** (input in Throttling tab › Max Retries): How many times a failed request is retried during an evaluation. 0 means no retries. Saved with Save.

## Other controls

### On the AI connections page
In No AI Connections:
- **Create Connection** (button): Opens the Add New Connection dialog. It shows in place of the list while the project has no connections.
In table › a row › ⋯ menu:
- **Edit** (menu item): Opens the connection's editor.
- **Duplicate** (menu item): Opens the Duplicate Connection dialog, which creates a copy of the connection under a new name.
- **Delete** (menu item)
In table › Duplicate Connection dialog:
- **Connection type** (choice): How Confident AI reaches your app. You can change this later. Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Name** (input): Give your endpoint a name to identify it. This must be unique within your project.
- **Set up with AI** (text area): Paste a curl command, your API docs, or describe your endpoint and we'll suggest the endpoint, headers, payload and output parsing for you to review.
- **Create** (button): Creates the copy and opens its editor. Also reads: Duplicate.
In table › Delete AI Connection dialog:
- **Delete** (button)
In Add New Connection dialog:
- **Set up with AI** (text area): Paste a curl command, your API docs, or describe your endpoint and we'll suggest the endpoint, headers, payload and output parsing for you to review.
### On the AI Connection page
- **Unsaved field** (button): Opens the tab that holds this unsaved field and scrolls to it. One shows for each field with unsaved changes, in the list that opens on hovering the unsaved changes count.
- **Save all** (button): Saves every field with unsaved changes that is valid to save, across all tabs.
- **Discard all** (button): Puts every field with unsaved changes back to its saved value, across all tabs, and drops any suggestions from Set up with AI that are waiting for review.
- **Connection type** (dropdown): Sets how Confident AI reaches the app and reads its reply: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, or Agent Handler, where the Confident Agent runs a handler and no endpoint is called. The choice saves at once. Switching to or from WebSocket clears the endpoint, and Agent Handler turns off the Body, Params, Headers, Authentication and Output Parsing tabs while keeping their settings. Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Endpoint URL** (input): The URL requests are sent to: wss:// for WebSocket, https:// otherwise. A valid URL saves by itself shortly after typing stops. It is turned off for Agent Handler connections, which have no endpoint. Also reads: wss://, https://.
- **Golden to ping with** (dropdown): Chooses whether Ping sends the single-turn test golden or the multi-turn test conversational golden. The choice is remembered for this connection in the browser. Choices: Ping Single-Turn Golden, Ping Multi-Turn Golden.
In General tab › Name:
- **Connection Name** (input): The connection's name, unique within the project. It is saved with Save.
- **Save** (button)
- **Cancel** (button)
In General tab › Internal:
- **Internal** (toggle): Routes requests through the Confident Agent rather than sending them straight to the endpoint, to reach apps behind a firewall. It saves at once. It is hidden for Agent Handler connections and turned off when the plan does not include internal AI connections.
- **Contact Sales to enable internal AI connections** (button): Opens the organization's subscription plans in a side drawer. Shows only when the plan does not include internal AI connections.
In General tab › Async Responses:
- **Async Responses** (toggle): When on, Confident AI does not wait for the endpoint's reply; the app posts its results back through the API using the test case ID from the payload. It saves at once, is hidden for Agent Handler connections, and is turned off for SSE Streaming, HTTP Streaming and WebSocket connections.
In Resources tab › Prompts:
- **Key** (input): The key this prompt is attached to the connection under. Every row needs a key and no two rows can share one. It is saved with the section's Save.
- **Prompt selector** (embedded): Chooses which of the project's text or message prompts this row attaches. Choosing one clears the row's version, commit, branch or label.
- **Prompt commit selector** (embedded): Chooses which version, commit, branch or label of the prompt is used. A branch or label stays live: each run uses the branch's current head commit or the label's current version.
- **Delete** (button)
- **Add** (button)
- **Save** (button)
- **Cancel** (button)
In Resources tab › Hyperparameters:
- **Key** (input): The hyperparameter's name. The input payload refers to its value as hyperparameter.<key>. Rows with an empty key are not saved.
- **Value** (input): The hyperparameter's value, kept as text. It is sent wherever the payload refers to the key and is logged on test runs.
- **Delete** (button)
- **Add** (button)
- **Save** (button)
- **Cancel** (button)
In Resources tab › MCP servers:
- **MCP server multi selector** (embedded): Chooses the project's HTTP MCP servers to attach to this connection. They are sent to the app only where the input payload refers to mcp.servers, each with its URL and a live access token. Saved with the section's Save.
- **Payload** (code editor): The JSON shape each attached MCP server is written into where the input payload refers to mcp.servers, built from mcp.server.label, mcp.server.url, mcp.server.description and mcp.server.headers. Saved with the section's Save.
- **Save** (button)
- **Cancel** (button)
- **Reset to default** (button): Puts the default server shape back in the Payload editor. Nothing is saved until Save.
In Throttling tab › Request Timeout:
- **Save** (button)
- **Cancel** (button)
In Throttling tab › Max Concurrency:
- **Save** (button)
- **Cancel** (button)
In Throttling tab › Max Retries:
- **Save** (button)
- **Cancel** (button)
In Throttling tab › Default Generations:
- **Generations per Input** (input): How many times each input is run through the connection during an evaluation. Above 1, an input's generations are grouped together and the evaluators run on each one. Saved with Save.
- **Save** (button)
- **Cancel** (button)
In Logs tab:
- **Search by source, status...** (search): Filters the request list and the request chart to the requests that match the text, such as a source or a status, and puts the time range back to the last 30 days.
In Body tab › Payload:
- **Reset** (button): Replaces what is in the editor with the default payload, or the default function in Code mode. Nothing is saved until Save.
- **Format** (button): Tidies the layout of the JSON payload, or of the Python code in Code mode. Nothing is saved until Save.
- **Cancel** (button)
- **Save** (button)
- **Full screen** (button): Opens the payload editor full screen, with the test golden and the payload preview beside it. Pressing it again, or Escape, goes back. Also reads: Exit full screen.
- **Editor** (code editor): The JSON template for the request payload. Shows in JSON Payload mode. It can refer to golden, conversationalGolden, confident, hyperparameter and mcp.servers values, which are filled in for each request. Clicking a golden or conversationalGolden reference opens the Edit Goldens dialog.
- **Golden** (button): Shows the single-turn test golden in the full screen golden panel and makes it the golden that Ping and the preview use.
- **Conversational Golden** (button): Shows the multi-turn test conversational golden in the full screen golden panel and makes it the golden that Ping and the preview use.
- **Save golden** (button): Saves the golden in the full screen golden panel as the connection's test golden. It is turned off while the golden is unchanged or invalid.
- **Import from dataset** (dropdown): Lists the project's datasets and, under each, its goldens. Choosing a golden puts it in the full screen golden panel and runs the preview with it. It is not saved as the test golden until Save golden.
- **Test golden** (code editor): The test golden the preview is built from, shown in full screen. Edits stay local until Save golden.
- **Run** (button): Builds the payload from what is in the editor and the test golden, and shows the result in the Preview panel. Shows in full screen, where it stands in for Preview Payload.
- **Preview** (code editor): Shows the exact payload that would be sent to the app, built with the current test golden, or the error if it could not be built. It is read only.
- **Mode** (selector): Switches the payload between JSON Payload, a JSON template, and Code, a Python function. The switch is saved with Save. Choices: JSON Payload, Code.
- **Preview Payload** (button): Builds the payload from what is in the editor and the test golden, and shows the exact payload that would be sent in a Preview panel under the editor. Nothing is sent to the app.
- **Edit Goldens** (button): Opens the Edit Goldens dialog to change the test golden that Ping and the preview fill the payload with. It reads Edit Golden or Edit Conversational Golden when the payload refers to only one kind, and is hidden when a JSON payload refers to neither. Also reads: Edit Golden, Edit Conversational Golden.
In Params tab › Query parameters:
- **Key** (input): The name of a query string parameter added to the URL of every request to the endpoint. Saved with Save.
- **Value** (input): The value of the query string parameter. Saved with Save.
- **Delete** (button)
- **Save** (button)
- **Cancel** (button)
In Headers tab › Custom endpoint headers:
- **Key** (input): The name of a header sent with every request to the endpoint. Saved with Save.
- **Value** (text area): The header's value, such as an API key or token. Line breaks are removed. Saved with Save.
- **Delete** (button)
- **Save** (button)
- **Cancel** (button)
In Authentication tab › Authentication:
- **Inline / Key Vault** (selector): Chooses where the credentials live. Inline stores them with the connection. Key Vault stores only secret names and reads the values from an Azure Key Vault on every request, and shows the vault fields. Shows once an Authentication Type is chosen, and is saved with Save. Choices: Inline, Key Vault.
- **Vault URL** (input): The URL of your Azure Key Vault instance. Secret names below are read from it at runtime.
- **Vault Tenant ID** (input): The Azure Active Directory tenant of the app registration that can read your vault.
- **Vault Client ID** (input): The Application (client) ID of the app registration that can read your vault.
- **Vault Client Secret** (input): The client secret of the app registration that can read your vault.
In Authentication tab › Authentication › Auth0:
- **Auth0 Domain** (input): Your Auth0 tenant domain, found in your Auth0 dashboard under Application settings.
- **Audience** (input): The API identifier that this token is authorized to access. Found in your Auth0 API settings.
- **Client ID Secret Name** (input): The name of the secret in your vault that stores the Auth0 Client ID.
- **Client Secret Secret Name** (input): The name of the secret in your vault that stores the Auth0 Client Secret.
- **Client ID** (input): Your Auth0 application Client ID. Found in your Auth0 Application settings.
- **Client Secret** (input): Your Auth0 application Client Secret. Found in your Auth0 Application settings.
In Authentication tab › Authentication › HMAC:
- **Header Key** (input): The HTTP header name where the computed HMAC signature will be sent.
- **Signature Prefix (optional)** (input): A prefix prepended to the HMAC-SHA256 signature before sending it as the header value.
- **Secret Name** (input): The name of the secret in your vault that stores the HMAC signing key.
- **Secret Key** (input): The secret key used to compute the HMAC-SHA256 signature of the request payload.
In Authentication tab › Authentication › Azure AD:
- **Grant Type** (selector): Client credentials: app-to-app auth using only client ID/secret. Password (ROPC): user-account auth, requires username/password. Choices: Client Credentials, Password (ROPC).
- **Tenant ID** (input): Your Azure AD tenant (directory) ID.
- **Client ID** (input): The application (client) ID of your Azure AD app registration.
- **Client Secret** (input): The client secret of your Azure AD app registration. Also reads: Client Secret Secret Name.
- **Scope** (input): The scope(s) to request from Azure AD, e.g. api://your-app-id/.default
In Authentication tab › Authentication › Azure AD › Password:
- **Username Secret Name** (input): The name of the secret in your vault that stores the username for ROPC authentication.
- **Password Secret Name** (input): The name of the secret in your vault that stores the password for ROPC authentication.
- **Username** (input): The username (typically user@domain.com) for ROPC authentication.
- **Password** (input): The user password for ROPC authentication.
In Authentication tab › Authentication › OAuth2 Client Credentials:
- **Token URL** (input): The token endpoint of your identity provider. Confident AI requests a new access token from it before the current one expires.
- **Client ID** (input): The client ID registered with your identity provider for Confident AI.
- **Scope (optional)** (input): The scope(s) to request, separated by spaces. Provide a scope, an audience, or both.
- **Audience (optional)** (input): The API identifier the token is issued for. Provide a scope, an audience, or both.
- **Client Authentication** (selector): mTLS: Confident AI presents a client certificate to the token endpoint instead of a secret. Client Secret: Confident AI sends the client ID and secret. Choices: mTLS, Client Secret.
- **Client Certificate Secret Name** (input): The name of the secret in your vault that stores the PEM client certificate.
- **Private Key Secret Name** (input): The name of the secret in your vault that stores the unencrypted PEM private key of the client certificate.
- **Client Certificate** (text area): The PEM client certificate your identity provider trusts for this client. Include any intermediate certificates after it.
- **Private Key** (text area): The unencrypted PEM private key of the client certificate.
- **Client Secret Secret Name** (input): The name of the secret in your vault that stores the client secret.
- **Client Secret** (input): The client secret registered with your identity provider.
- **CA Certificate (optional)** (text area): Only needed when your token endpoint uses a certificate from a private certificate authority. Paste the PEM CA certificate chain.
In Authentication tab › Authentication › Custom Token Request:
- **Token URL** (input): The endpoint of your token service. Confident AI sends a POST request to it to get a bearer token before calling your AI app.
- **Client ID Secret Name** (input): The name of the secret in your vault that stores the client ID.
- **Client ID** (input): The client ID your token service expects.
- **Client ID Header** (input): The request header your token service reads the client ID from.
- **Client Secret Secret Name** (input): The name of the secret in your vault that stores the client secret.
- **Client Secret** (input): The client secret your token service expects.
- **Client Secret Header** (input): The request header your token service reads the client secret from.
- **Request Body (optional)** (text area): A JSON body sent with the token request, such as the claims the token should carry.
- **Client Certificate Secret Name (optional)** (input): Only needed when your token service requires mTLS. The name of the secret in your vault that stores the PEM client certificate.
- **Private Key Secret Name (optional)** (input): Only needed when your token service requires mTLS. The name of the secret in your vault that stores the unencrypted PEM private key of the client certificate.
- **Client Certificate (optional)** (text area): Only needed when your token service requires mTLS. The PEM client certificate it trusts. Include any intermediate certificates after it.
- **Private Key (optional)** (text area): Only needed when your token service requires mTLS. The unencrypted PEM private key of the client certificate.
- **CA Certificate (optional)** (text area): Only needed when your token service uses a certificate from a private certificate authority. Paste the PEM CA certificate chain.
- **Token Path (optional)** (input): Where the token is in your token service's JSON response, separated by dots, such as access_token or data.token. Leave empty if the response body is the token itself.
- **Token Lifetime in Seconds (optional)** (input): How long a token stays valid. Confident AI reuses a token and requests a new one 5 minutes before it expires. Leave empty to request a new token before every call to your AI app.
In Authentication tab › Authentication › AWS Signature V4:
- **Access key ID** (input): The access key ID of the IAM user or role allowed to call your AI app.
- **Secret access key secret name** (input): The name of the secret in your vault that stores the secret access key.
- **Secret access key** (input): Signs every request to your AI app. It is never sent.
- **Region** (input): The AWS region your AI app is in.
- **Service** (input): The AWS service the signature is scoped to.
In Authentication tab › Authentication:
- **Save** (button)
- **Cancel** (button)
- **Contact Sales to enable Authentication on AI connections** (button): Opens the organization's subscription plans in a side drawer. Shows only when the plan does not include authentication on AI connections; inline HMAC is not affected.
In Output Parsing tab › Actual output parsing › JSON Key Path tab:
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Actual output parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Actual output parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
In Output Parsing tab › Actual output parsing › SSE Streaming:
- **Accumulate Events** (toggle): When enabled, every matching streamed frame is concatenated to build the final value. Enable this only if your server streams incremental deltas (e.g. token-by-token) and never sends a complete final snapshot. Leave it off when the last frame already contains the full output.
In Output Parsing tab › Actual output parsing:
- **Cancel** (button)
In Output Parsing tab › Retrieval context parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Retrieval context parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Retrieval context parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Tools called parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Tools called parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Tools called parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › State parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › State parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › State parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Turn metadata parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Turn metadata parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Turn metadata parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Metadata parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the value in the response: a JSON key, or a list index when the step type is List Index. An index is a whole number such as 0 or -1. The path is saved with the section's Save. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Metadata parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Metadata parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
- **Merge Metadata** (toggle): When on, the metadata extracted from the response is layered over the golden's metadata, with the response winning on shared keys. When off, it replaces the golden's metadata. Saved with the section's Save.
In Output Parsing tab › Generation usage parsing:
- **Input Token Count / Output Token Count / Token Cost** (selector): Switches the section between the parser for Input Token Count, Output Token Count and Token Cost. Each has its own key path or transformer and its own Save. The section is hidden while Async Responses is on. Choices: Input Token Count, Output Token Count, Token Cost.
In Output Parsing tab › Generation usage parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the selected usage value in the response: a JSON key, or a list index when the step type is List Index. Input Token Count, Output Token Count and Token Cost each keep their own path. Also reads: List Index.
- **Path step type** (dropdown): Sets whether this step of the path is a JSON Key or a List Index. Changing it clears what the step held. Choices: JSON Key, List Index.
- **Remove** (button): Removes this step from the path.
- **Add** (button)
In Output Parsing tab › Generation usage parsing › Transformer tab:
- **Project transformer selector** (embedded): Chooses a project transformer to extract this value from the response in place of a key path. The section's Save applies it while the Transformer tab is open.
In Output Parsing tab › Generation usage parsing:
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Generation usage parsing › JSON Key Path tab:
- **JSON Key** (input): One step of the path to the selected usage value in the response: a JSON key, or a list index when the step type is List Index. Input Token Count, Output Token Count and Token Cost each keep their own path. Also reads: List Index.
- **JSON Key** (input): One step of the path to the selected usage value in the response: a JSON key, or a list index when the step type is List Index. Input Token Count, Output Token Count and Token Cost each keep their own path. Also reads: List Index.
In Response tab:
- **Pause** (button): Pauses the greeting audio. The player shows only when the response carries a greeting with audio.
- **Play** (button): Plays the greeting audio that came back with the response. The player shows only when the response carries a greeting with audio.
- **Seek** (input): Moves playback of the greeting audio to another point in the clip.
- **Playback speed** (button): Steps the greeting audio's speed through 1x, 1.5x, 2x and 0.75x.
- **Response body** (code editor): Shows the response from the last ping as JSON. It is read only.
In Parsing Status tab:
- **View transformer** (button): Opens the transformer that parsed this field in a side drawer. Shows on a field that a project transformer parsed.
In plain view:
- **Open in transformer** (embedded): Lists the project's transformers. Choosing one, or typing a new name to create one, opens the transformer editor in a side drawer with the response shown here as its test data. Shows only for a project's connections.
- **View trace** (button): Opens the trace the app recorded for this ping in a side drawer. Shows once that trace has arrived; until then a Waiting for trace dot shows in its place.
- **Fix with AI** (button): Opens the Fix with AI drawer, which reads the failed response and suggests changes to the connection. Shows only for a project's connections, when the ping errored or a field could not be parsed.
In Fix with AI drawer › each collapsible:
- **Include this change** (checkbox): Includes or leaves out this suggested change when Save changes is pressed. Every change starts included, and at least one must stay included to save.
- **Copy** (button): Copies the incoming value of this suggested change. Also reads: Copied.
In Fix with AI drawer:
- **Discard** (button): Throws away every suggested change, leaving the connection as it is saved.
- **Save changes** (button): Saves the included changes to the connection and closes the drawer.
In Set up with AI drawer › each collapsible:
- **Include this change** (checkbox): Includes or leaves out this suggested change when Save changes is pressed. Every change starts included, and at least one must stay included to save.
- **Copy** (button): Copies the incoming value of this suggested change. Also reads: Copied.
In Set up with AI drawer:
- **Paste a curl command, API docs, or describe your endpoint…** (input): Takes a curl command, API docs or a description of the endpoint. Submitting it sends the text to an LLM, which returns suggested changes to the connection's fields to review. Shows while there are no suggested changes waiting.
- **Discard** (button): Throws away every suggested change, leaving the connection as it is saved.
- **Save changes** (button): Saves the included changes to the connection and closes the drawer.
In Edit Goldens dialog:
- **Single Turn / Multi Turn** (selector): Switches the dialog between the single-turn test golden and the multi-turn test conversational golden. Shows only when the payload can use both, as a Code payload always can. Choices: Single Turn, Multi Turn.
- **Import from dataset** (dropdown): Lists the project's datasets and, under each, its goldens. Choosing a golden replaces the editor's contents with it.
- **Golden** (code editor): The test golden that Ping and the payload preview fill the payload with. Save stores it on the connection and is turned off while the golden is invalid.
- **Reset** (button): Replaces the golden in the editor with the default example golden. Nothing is saved until Save.
- **Persona selector** (embedded): Sets the golden's persona to one of the project's personas, or clears it. It is turned off while the golden is invalid.
- **Cancel** (button)
- **Save** (button)

## Principles

1. Use the app's own words for every control and status. Do not rename them.
2. Say where a control is before saying what it does.
3. Never say a step was done. Only the user does that, in the app.
4. Do not state what must be set up first. If the app says something is missing, read out what it says.
5. A control can be hidden by the user's plan, their permissions or a narrow window. If they cannot see one, say it may be hidden for them.

## What to tell the user

- Where the next control is and what they will see after using it.
- What to do next once that step is finished.
