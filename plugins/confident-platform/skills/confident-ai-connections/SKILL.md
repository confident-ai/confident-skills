---
# GENERATED FILE. Do not edit it, here or in confident-skills.
# Source is packages/shared/src/semantic-layer/semantics/ai-connections.ts in confident-cloud.
# Render it again with pnpm --filter @confident/backend semantic-layer:generate
name: confident-ai-connections
description: >
  Find your way around the AI connections pages of the Confident AI web app by
  hand: where each setting of a connection is, what each control means, and
  the order to fill them in. TRIGGER when the user asks where something is or
  what a control means on the AI connections page or in an AI connection's
  editor in Confident AI, or wants to be walked through setting a connection's
  payload, headers, authentication, output parsing or throttling themselves in
  the web app. DO NOT TRIGGER to connect or register an app as an AI
  connection for the user, or to fix one that is inactive or failing its ping
  (use the confident-eval-setup skill), for an app with no HTTP endpoint,
  handler mode or an Agent Handler connection (use the confident-agent-handler
  skill), or to change the user's code or send traces; other Confident AI
  skills cover those.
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

- **New AI Connection** (button): Opens Add New Connection dialog.
- **Connection type** (choice in Add New Connection dialog): How Confident AI reaches your app. You can change this later. Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Name** (input in Add New Connection dialog): Give your endpoint a name to identify it. This must be unique within your project.
- **Create** (button in Add New Connection dialog)

Creating a connection opens its editor. The endpoint field, Ping and the tabs described next are all there.

### 3. Let AI fill it in, if you have a curl command or API docs

- **Set up with AI** (button): Opens Set up with AI drawer. Also reads: Resume setup.

What it suggests is a draft. Nothing changes until the suggestions are saved.

### 4. Set what each request sends

- **Editor** (code editor in Body tab › Payload)
- **Add** (button in Headers tab › Custom endpoint headers)
- **Add** (button in Params tab › Query parameters)

The Body tab holds the payload, the Headers tab the headers and the Params tab the query parameters. Each section has its own Save.

### 5. Authenticate, if the endpoint needs it

- **Authentication Type** (dropdown in Authentication tab › Authentication): Inline: credentials are stored with this AI connection. Key Vault: only secret names are stored, and the values are read from your Azure Key Vault on every request. Choices: Auth0, Azure AD, OAuth2 Client Credentials, Custom Token Request, AWS Signature V4, HMAC.

The fields under it change with the type chosen. A fixed API key can go in the Headers tab instead.

### 6. Say where the output is in the response

- **JSON Key** (input in Output Parsing tab › Actual output parsing › JSON Key Path tab): Also reads: List Index.
- **Save** (button in Output Parsing tab › Actual output parsing)

The Output Parsing tab has one section per thing read from the response. Actual output is the one an evaluation needs. The rest, such as retrieval context and tools called, are for metrics that use them.

### 7. Test it

- **Ping** (button)
- **Parsed / Raw** (selector in Response tab): Choices: Parsed, Raw.

A ping sends a test golden to the endpoint. The Response tab shows what came back and the Parsing Status tab shows what was read from it.

### 8. Tune how it is called

- **Timeout** (input in Throttling tab › Request Timeout)
- **Max Concurrent Requests** (input in Throttling tab › Max Concurrency)
- **Max Retries** (input in Throttling tab › Max Retries)

## Other controls

### On the AI connections page
In No AI Connections (shows when project.aIConnections === null || project.aIConnections.length === 0):
- **Create Connection** (button): Opens Add New Connection dialog.
In table › a row › ⋯ menu:
- **Edit** (menu item)
- **Duplicate** (menu item): Opens Duplicate Connection dialog.
- **Delete** (menu item): Opens Delete AI Connection dialog.
In table › Duplicate Connection dialog:
- **Connection type** (choice): How Confident AI reaches your app. You can change this later. Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Name** (input): Give your endpoint a name to identify it. This must be unique within your project.
- **Set up with AI** (text area): Paste a curl command, your API docs, or describe your endpoint and we'll suggest the endpoint, headers, payload and output parsing for you to review.
- **Create** (button): Also reads: Duplicate.
In table › Delete AI Connection dialog:
- **Delete** (button)
In Add New Connection dialog:
- **Set up with AI** (text area): Paste a curl command, your API docs, or describe your endpoint and we'll suggest the endpoint, headers, payload and output parsing for you to review.
### On the AI Connection page
- **Unsaved field** (button with no words on it)
- **Save all** (button)
- **Discard all** (button)
- **Connection type** (dropdown with no words on it): Choices: HTTP Response, SSE Streaming, HTTP Streaming, WebSocket, Agent Handler.
- **Endpoint URL** (input): Also reads: wss://, https://.
- **Golden to ping with** (dropdown with no words on it): Choices: Ping Single-Turn Golden, Ping Multi-Turn Golden.
In General tab › Name:
- **Connection Name** (input)
- **Save** (button)
- **Cancel** (button)
In General tab › Internal:
- **Internal** (toggle)
- **Contact Sales to enable internal AI connections** (button)
In General tab › Async Responses:
- **Async Responses** (toggle)
In Resources tab › Prompts:
- **Key** (input)
- **Prompt selector** (embedded)
- **Prompt commit selector** (embedded)
- **Delete** (button)
- **Add** (button)
- **Save** (button)
- **Cancel** (button)
In Resources tab › Hyperparameters:
- **Key** (input)
- **Value** (input)
- **Delete** (button)
- **Add** (button)
- **Save** (button)
- **Cancel** (button)
In Resources tab › MCP servers:
- **MCP server multi selector** (embedded)
- **Payload** (code editor)
- **Save** (button)
- **Cancel** (button)
- **Reset to default** (button)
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
- **Generations per Input** (input)
- **Save** (button)
- **Cancel** (button)
In Logs tab:
- **Search by source, status...** (search)
In Body tab › Payload:
- **Reset** (button)
- **Format** (button)
- **Cancel** (button)
- **Save** (button)
- **Full screen** (button): Also reads: Exit full screen.
- **Editor** (code editor with no words on it)
- **Golden** (button)
- **Conversational Golden** (button)
- **Save golden** (button)
- **Import from dataset** (dropdown)
- **Test golden** (code editor with no words on it)
- **Run** (button)
- **Preview** (code editor with no words on it)
- **Mode** (selector): Choices: JSON Payload, Code. Shows when payloadModes.length > 1.
- **Preview Payload** (button)
- **Edit Goldens** (button): Also reads: Edit Golden, Edit Conversational Golden. Shows when referencedGoldenTypes.length > 0.
In Params tab › Query parameters:
- **Key** (input)
- **Value** (input)
- **Delete** (button)
- **Save** (button)
- **Cancel** (button)
In Headers tab › Custom endpoint headers:
- **Key** (input)
- **Value** (text area)
- **Delete** (button)
- **Save** (button)
- **Cancel** (button)
In Authentication tab › Authentication:
- **Inline / Key Vault** (selector): Choices: Inline, Key Vault.
- **Vault URL** (input): The URL of your Azure Key Vault instance. Secret names below are read from it at runtime.
- **Vault Tenant ID** (input): The Azure Active Directory tenant of the app registration that can read your vault.
- **Vault Client ID** (input): The Application (client) ID of the app registration that can read your vault.
- **Vault Client Secret** (input): The client secret of the app registration that can read your vault.
In Authentication tab › Authentication › Auth0 (shows when authorizationConfig.authType is Auth0):
- **Auth0 Domain** (input): Your Auth0 tenant domain, found in your Auth0 dashboard under Application settings.
- **Audience** (input): The API identifier that this token is authorized to access. Found in your Auth0 API settings.
- **Client ID Secret Name** (input): The name of the secret in your vault that stores the Auth0 Client ID.
- **Client Secret Secret Name** (input): The name of the secret in your vault that stores the Auth0 Client Secret.
- **Client ID** (input): Your Auth0 application Client ID. Found in your Auth0 Application settings.
- **Client Secret** (input): Your Auth0 application Client Secret. Found in your Auth0 Application settings.
In Authentication tab › Authentication › HMAC (shows when authorizationConfig.authType is HMAC):
- **Header Key** (input): The HTTP header name where the computed HMAC signature will be sent.
- **Signature Prefix (optional)** (input): A prefix prepended to the HMAC-SHA256 signature before sending it as the header value.
- **Secret Name** (input): The name of the secret in your vault that stores the HMAC signing key.
- **Secret Key** (input): The secret key used to compute the HMAC-SHA256 signature of the request payload.
In Authentication tab › Authentication › Azure AD (shows when authorizationConfig.authType is Azure AD):
- **Grant Type** (selector): Client credentials: app-to-app auth using only client ID/secret. Password (ROPC): user-account auth, requires username/password. Choices: Client Credentials, Password (ROPC).
- **Tenant ID** (input): Your Azure AD tenant (directory) ID.
- **Client ID** (input): The application (client) ID of your Azure AD app registration.
- **Client Secret** (input): The client secret of your Azure AD app registration. Also reads: Client Secret Secret Name.
- **Scope** (input): The scope(s) to request from Azure AD, e.g. api://your-app-id/.default
In Authentication tab › Authentication › Azure AD › Password (shows when grantType is Password):
- **Username Secret Name** (input): The name of the secret in your vault that stores the username for ROPC authentication.
- **Password Secret Name** (input): The name of the secret in your vault that stores the password for ROPC authentication.
- **Username** (input): The username (typically user@domain.com) for ROPC authentication.
- **Password** (input): The user password for ROPC authentication.
In Authentication tab › Authentication › OAuth2 Client Credentials (shows when authorizationConfig.authType is OAuth2 Client Credentials):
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
In Authentication tab › Authentication › Custom Token Request (shows when authorizationConfig.authType is Custom Token Request):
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
In Authentication tab › Authentication › AWS Signature V4 (shows when authorizationConfig.authType is AWS Signature V4):
- **Access key ID** (input): The access key ID of the IAM user or role allowed to call your AI app.
- **Secret access key secret name** (input): The name of the secret in your vault that stores the secret access key.
- **Secret access key** (input): Signs every request to your AI app. It is never sent.
- **Region** (input): The AWS region your AI app is in.
- **Service** (input): The AWS service the signature is scoped to.
In Authentication tab › Authentication:
- **Save** (button)
- **Cancel** (button)
- **Contact Sales to enable Authentication on AI connections** (button)
In Output Parsing tab › Actual output parsing › JSON Key Path tab:
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Actual output parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Actual output parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
In Output Parsing tab › Actual output parsing › SSE Streaming (shows when responseMode is SSE Streaming):
- **Accumulate Events** (toggle): When enabled, every matching streamed frame is concatenated to build the final value. Enable this only if your server streams incremental deltas (e.g. token-by-token) and never sends a complete final snapshot. Leave it off when the last frame already contains the full output. Shows when allowed === true.
In Output Parsing tab › Actual output parsing:
- **Cancel** (button)
In Output Parsing tab › Retrieval context parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Retrieval context parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Retrieval context parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Tools called parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Tools called parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Tools called parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › State parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › State parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › State parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Turn metadata parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Turn metadata parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Turn metadata parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Metadata parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Metadata parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Metadata parsing:
- **SSE Event Name *** (input): Matches frames by the event: field of the stream (e.g. last_message). Set this, the payload type, or both — a frame has to satisfy every field you fill in. Leave both blank to accumulate every frame's output.
- **SSE Payload Type *** (input): Matches frames by the type field inside the data: payload (e.g. MESSAGES_SNAPSHOT). Use this for streams that discriminate frames in the payload instead of the event: field, such as AG-UI.
- **Save** (button)
- **Cancel** (button)
- **Merge Metadata** (toggle)
In Output Parsing tab › Generation usage parsing:
- **Input Token Count / Output Token Count / Token Cost** (selector): Choices: Input Token Count, Output Token Count, Token Cost.
In Output Parsing tab › Generation usage parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **Path step type** (dropdown): Choices: JSON Key, List Index.
- **Remove** (button)
- **Add** (button)
In Output Parsing tab › Generation usage parsing › Transformer tab:
- **Project transformer selector** (embedded)
In Output Parsing tab › Generation usage parsing:
- **Save** (button)
- **Cancel** (button)
In Output Parsing tab › Generation usage parsing › JSON Key Path tab:
- **JSON Key** (input): Also reads: List Index.
- **JSON Key** (input): Also reads: List Index.
In Response tab:
- **Pause** (button)
- **Play** (button)
- **Seek** (input with no words on it)
- **Playback speed** (button with no words on it)
- **Response body** (code editor with no words on it)
In Parsing Status tab:
- **View transformer** (button): Shows when source?.kind === "transformer" && source.transformer && handleViewTransformer.
In plain view:
- **Open in transformer** (embedded)
- **View trace** (button): Opens Trace drawer.
- **Fix with AI** (button): Opens Fix with AI drawer.
In Fix with AI drawer › each collapsible:
- **Include this change** (checkbox with no words on it)
- **Copy** (button): Also reads: Copied.
In Fix with AI drawer:
- **Discard** (button)
- **Save changes** (button)
In Set up with AI drawer › each collapsible:
- **Include this change** (checkbox with no words on it)
- **Copy** (button): Also reads: Copied.
In Set up with AI drawer:
- **Paste a curl command, API docs, or describe your endpoint…** (input)
- **Discard** (button)
- **Save changes** (button)
In Edit Goldens dialog:
- **Single Turn / Multi Turn** (selector): Choices: Single Turn, Multi Turn. Shows when goldenTypes.length > 1.
- **Import from dataset** (dropdown)
- **Golden** (code editor with no words on it)
- **Reset** (button)
- **Persona selector** (embedded)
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
