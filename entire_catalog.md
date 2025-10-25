## Available Langflow Components

**Total:** 291 components across 90 categories


### FAISS (1 components)

#### FAISS
**Description:** FAISS Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `allow_dangerous_deserialization` (bool), `index_name` (str), `number_of_results` (int), `persist_directory` (str), `search_query` (query), `should_cache_vector_store` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### NOTION (8 components)

#### Add Content to Page 
**Description:** Convert markdown text to Notion blocks and append them to a Notion page.
**Inputs:** `block_id` (str), `markdown_text` (str), `notion_secret` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Create Page 
**Description:** A component for creating Notion pages.
**Inputs:** `database_id` (str), `notion_secret` (str), `properties_json` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### List Database Properties 
**Description:** Retrieve properties of a Notion database.
**Inputs:** `database_id` (str), `notion_secret` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### List Pages 
**Description:** Query a Notion database with filtering and sorting. The input should be a JSON string containing the 'filter' and 'sorts' objects. Example input:
{"filter": {"property": "Status", "select": {"equals": "Done"}}, "sorts": [{"timestamp": "created_time", "direction": "descending"}]}
**Inputs:** `database_id` (str), `notion_secret` (str), `query_json` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### List Users 
**Description:** Retrieve users from Notion.
**Inputs:** `notion_secret` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Page Content Viewer 
**Description:** Retrieve the content of a Notion page as plain text.
**Inputs:** `notion_secret` (str), `page_id` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Search 
**Description:** Searches all pages and databases that have been shared with an integration.
**Inputs:** `filter_value` (str) [options: page, database], `notion_secret` (str), `query` (str), `sort_direction` (str) [options: ascending, descending]
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Update Page Property 
**Description:** Update the properties of a Notion page.
**Inputs:** `notion_secret` (str), `page_id` (str), `properties` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

### AGENTQL (1 components)

#### Extract Web Data
**Description:** Extracts structured data from a web page using an AgentQL query or a Natural Language description.
**Inputs:** `api_key` (str), `is_screenshot_enabled` (bool), `is_scroll_to_bottom_enabled` (bool), `is_stealth_mode_enabled` (bool), `mode` (str) [options: fast, standard], `prompt` (str), `query` (str), `timeout` (int), `url` (str), `wait_for` (int)
**Outputs:** `data` (Message)

### AGENTS (2 components)

#### Agent
**Description:** Define the agent's instructions, then enter a task to complete using tools.
**Inputs:** `tools` (other), `add_current_date_tool` (bool), `agent_description` (str), `agent_llm` (str) [options: Anthropic, Google Generative AI, OpenAI], `api_key` (str), `format_instructions` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `max_retries` (int), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str) [options: gpt-4o-mini, gpt-4o, gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4-turbo, gpt-4-turbo-preview, gpt-4, gpt-3.5-turbo, gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-chat-latest, o1, o3-mini, o3, o3-pro, o4-mini, o4-mini-high], `n_messages` (int), `openai_api_base` (str), `output_schema` (table), `seed` (int), `system_prompt` (str), `temperature` (slider), `timeout` (int), `verbose` (bool)
**Outputs:** `response` (Message)

#### MCP Tools
**Description:** Connect to an MCP server to use its tools.
**Inputs:** `mcp_server` (mcp), `tool` (str), `tool_placeholder` (str)
**Outputs:** `response` (Message)

### AIML (2 components)

#### AI/ML API
**Description:** Generates text using AI/ML API LLMs.
**Inputs:** `aiml_api_base` (str), `api_key` (str), `input_value` (str), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### AI/ML API Embeddings
**Description:** Generate embeddings using the AI/ML API.
**Inputs:** `aiml_api_key` (str), `model_name` (str) [options: text-embedding-3-small, text-embedding-3-large, text-embedding-ada-002]
**Outputs:** `embeddings` (Message)

### AMAZON (3 components)

#### Amazon Bedrock Embeddings
**Description:** Generate embeddings using Amazon Bedrock models.
**Inputs:** `aws_access_key_id` (str), `aws_secret_access_key` (str), `aws_session_token` (str), `credentials_profile_name` (str), `endpoint_url` (str), `model_id` (str) [options: amazon.titan-embed-text-v1, amazon.titan-embed-text-v2:0, cohere.embed-english-v3, cohere.embed-multilingual-v3], `region_name` (str) [options: us-west-2, us-west-1, us-gov-west-1, us-gov-east-1, us-east-2, us-east-1, sa-east-1, me-south-1, me-central-1, il-central-1, eu-west-3, eu-west-2, eu-west-1, eu-south-2, eu-south-1, eu-north-1, eu-central-2, eu-central-1, cn-northwest-1, cn-north-1, ca-west-1, ca-central-1, ap-southeast-5, ap-southeast-4, ap-southeast-3, ap-southeast-2, ap-southeast-1, ap-south-2, ap-south-1, ap-northeast-3, ap-northeast-2, ap-northeast-1, ap-east-1, af-south-1]
**Outputs:** `embeddings` (Message)

#### Amazon Bedrock
**Description:** Generate text using Amazon Bedrock LLMs.
**Inputs:** `aws_access_key_id` (str), `aws_secret_access_key` (str), `aws_session_token` (str), `credentials_profile_name` (str), `endpoint_url` (str), `input_value` (str), `model_id` (str) [options: amazon.titan-text-express-v1, amazon.titan-text-lite-v1, amazon.titan-text-premier-v1:0, anthropic.claude-v2, anthropic.claude-v2:1, anthropic.claude-3-sonnet-20240229-v1:0, anthropic.claude-3-5-sonnet-20240620-v1:0, anthropic.claude-3-5-sonnet-20241022-v2:0, anthropic.claude-3-haiku-20240307-v1:0, anthropic.claude-3-5-haiku-20241022-v1:0, anthropic.claude-3-opus-20240229-v1:0, anthropic.claude-instant-v1, ai21.jamba-instruct-v1:0, ai21.j2-mid-v1, ai21.j2-ultra-v1, ai21.jamba-1-5-large-v1:0, ai21.jamba-1-5-mini-v1:0, cohere.command-text-v14, cohere.command-light-text-v14, cohere.command-r-v1:0, cohere.command-r-plus-v1:0, meta.llama2-13b-chat-v1, meta.llama2-70b-chat-v1, meta.llama3-8b-instruct-v1:0, meta.llama3-70b-instruct-v1:0, meta.llama3-1-8b-instruct-v1:0, meta.llama3-1-70b-instruct-v1:0, meta.llama3-1-405b-instruct-v1:0, meta.llama3-2-1b-instruct-v1:0, meta.llama3-2-3b-instruct-v1:0, meta.llama3-2-11b-instruct-v1:0, meta.llama3-2-90b-instruct-v1:0, mistral.mistral-7b-instruct-v0:2, mistral.mixtral-8x7b-instruct-v0:1, mistral.mistral-large-2402-v1:0, mistral.mistral-large-2407-v1:0, mistral.mistral-small-2402-v1:0], `model_kwargs` (dict), `region_name` (str) [options: us-west-2, us-west-1, us-gov-west-1, us-gov-east-1, us-east-2, us-east-1, sa-east-1, me-south-1, me-central-1, il-central-1, eu-west-3, eu-west-2, eu-west-1, eu-south-2, eu-south-1, eu-north-1, eu-central-2, eu-central-1, cn-northwest-1, cn-north-1, ca-west-1, ca-central-1, ap-southeast-5, ap-southeast-4, ap-southeast-3, ap-southeast-2, ap-southeast-1, ap-south-2, ap-south-1, ap-northeast-3, ap-northeast-2, ap-northeast-1, ap-east-1, af-south-1], `stream` (bool), `system_message` (str)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### S3 Bucket Uploader
**Description:** Uploads files to S3 bucket.
**Inputs:** `data_inputs` (other), `aws_access_key_id` (str), `aws_secret_access_key` (str), `bucket_name` (str), `s3_prefix` (str), `strategy` (str) [options: Store Data, Store Original File], `strip_path` (bool)
**Outputs:** `data` (Message)

### ANTHROPIC (1 components)

#### Anthropic
**Description:** Generate text using Anthropic's Messages API and models.
**Inputs:** `api_key` (str), `base_url` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: claude-opus-4-20250514, claude-sonnet-4-20250514, claude-3-7-sonnet-latest, claude-3-5-sonnet-latest, claude-3-5-haiku-latest, claude-3-opus-latest], `stream` (bool), `system_message` (str), `temperature` (slider), `tool_model_enabled` (bool)
**Outputs:** `text_output` (Message), `model_output` (Message)

### APIFY (1 components)

#### Apify Actors
**Description:** Use Apify Actors to extract data from hundreds of places fast. This component can be used in a flow to retrieve data or as a tool with an agent.
**Inputs:** `actor_id` (str), `apify_token` (str), `dataset_fields` (str), `flatten_dataset` (bool), `run_input` (str)
**Outputs:** `output` (Message), `tool` (Message)

### ARXIV (1 components)

#### arXiv
**Description:** Search and retrieve papers from arXiv.org
**Inputs:** `max_results` (int), `search_query` (str), `search_type` (str) [options: all, title, abstract, author, cat]
**Outputs:** `dataframe` (Message)

### ASSEMBLYAI (5 components)

#### AssemblyAI Get Subtitles
**Description:** Export your transcript in SRT or VTT format for subtitles and closed captions
**Inputs:** `transcription_result` (other), `api_key` (str), `chars_per_caption` (int), `subtitle_format` (str) [options: srt, vtt]
**Outputs:** `subtitles` (Message)

#### AssemblyAI LeMUR
**Description:** Apply Large Language Models to spoken data using the AssemblyAI LeMUR framework
**Inputs:** `transcription_result` (other), `api_key` (str), `endpoint` (str) [options: task, summary, question-answer], `final_model` (str) [options: claude3_5_sonnet, claude3_opus, claude3_haiku, claude3_sonnet], `max_output_size` (int), `prompt` (str), `questions` (str), `temperature` (float), `transcript_ids` (str)
**Outputs:** `lemur_response` (Message)

#### AssemblyAI List Transcripts
**Description:** Retrieve a list of transcripts from AssemblyAI with filtering options
**Inputs:** `api_key` (str), `created_on` (str), `limit` (int), `status_filter` (str) [options: all, queued, processing, completed, error], `throttled_only` (bool)
**Outputs:** `transcript_list` (Message)

#### AssemblyAI Poll Transcript
**Description:** Poll for the status of a transcription job using AssemblyAI
**Inputs:** `transcript_id` (other), `api_key` (str), `polling_interval` (float)
**Outputs:** `transcription_result` (Message)

#### AssemblyAI Start Transcript
**Description:** Create a transcription job for an audio file using AssemblyAI with advanced options
**Inputs:** `audio_file` (file), `api_key` (str), `audio_file_url` (str), `format_text` (bool), `language_code` (str), `language_detection` (bool), `punctuate` (bool), `speaker_labels` (bool), `speakers_expected` (str), `speech_model` (str) [options: best, nano]
**Outputs:** `transcript_id` (Message)

### AZURE (2 components)

#### Azure OpenAI
**Description:** Generate text using Azure OpenAI LLMs.
**Inputs:** `api_key` (str), `api_version` (str) [options: 2025-02-01-preview, 2025-01-01-preview, 2024-12-01-preview, 2024-10-01-preview, 2024-09-01-preview, 2024-08-01-preview, 2024-07-01-preview, 2024-06-01, 2024-03-01-preview, 2024-02-15-preview, 2023-12-01-preview, 2023-05-15], `azure_deployment` (str), `azure_endpoint` (str), `input_value` (str), `max_tokens` (int), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Azure OpenAI Embeddings
**Description:** Generate embeddings using Azure OpenAI models.
**Inputs:** `api_key` (str), `api_version` (str) [options: 2022-12-01, 2023-03-15-preview, 2023-05-15, 2023-06-01-preview, 2023-07-01-preview, 2023-08-01-preview], `azure_deployment` (str), `azure_endpoint` (str), `dimensions` (int), `model` (str) [options: text-embedding-3-small, text-embedding-3-large, text-embedding-ada-002]
**Outputs:** `embeddings` (Message)

### BAIDU (1 components)

#### Qianfan
**Description:** Generate text using Baidu Qianfan LLMs.
**Inputs:** `endpoint` (str), `input_value` (str), `model` (str) [options: EB-turbo-AppBuilder, Llama-2-70b-chat, ERNIE-Bot-turbo-AI, ERNIE-Lite-8K-0308, ERNIE-Speed, Qianfan-Chinese-Llama-2-13B, ERNIE-3.5-8K, BLOOMZ-7B, Qianfan-Chinese-Llama-2-7B, XuanYuan-70B-Chat-4bit, AquilaChat-7B, ERNIE-Bot-4, Llama-2-13b-chat, ChatGLM2-6B-32K, ERNIE-Bot, ERNIE-Speed-128k, ERNIE-4.0-8K, Qianfan-BLOOMZ-7B-compressed, ERNIE Speed, Llama-2-7b-chat, Mixtral-8x7B-Instruct, ERNIE 3.5, ERNIE Speed-AppBuilder, ERNIE-Speed-8K, Yi-34B-Chat], `penalty_score` (float), `qianfan_ak` (str), `qianfan_sk` (str), `stream` (bool), `system_message` (str), `temperature` (float), `top_p` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

### BING (1 components)

#### Bing Search API
**Description:** Call the Bing Search API.
**Inputs:** `bing_search_url` (str), `bing_subscription_key` (str), `input_value` (str), `k` (int)
**Outputs:** `dataframe` (Message), `tool` (Message)

### CASSANDRA (3 components)

#### Cassandra
**Description:** Cassandra Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `batch_size` (int), `body_search` (str), `cluster_kwargs` (dict), `database_ref` (str), `enable_body_search` (bool), `keyspace` (str), `number_of_results` (int), `search_filter` (dict), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: Similarity, Similarity with score threshold, MMR (Max Marginal Relevance)], `setup_mode` (str) [options: Sync, Async, Off], `should_cache_vector_store` (bool), `table_name` (str), `token` (str), `ttl_seconds` (int), `username` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### Cassandra Chat Memory
**Description:** Retrieves and store chat messages from Apache Cassandra.
**Inputs:** `cluster_kwargs` (dict), `database_ref` (str), `keyspace` (str), `session_id` (str), `table_name` (str), `token` (str), `username` (str)
**Outputs:** `memory` (Message)

#### Cassandra Graph
**Description:** Cassandra Graph Vector Store
**Inputs:** `embedding` (other), `ingest_data` (other), `cluster_kwargs` (dict), `database_ref` (str), `depth` (int), `keyspace` (str), `number_of_results` (int), `search_filter` (dict), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: Traversal, MMR traversal, Similarity, Similarity with score threshold, MMR (Max Marginal Relevance)], `setup_mode` (str) [options: Sync, Off], `should_cache_vector_store` (bool), `table_name` (str), `token` (str), `username` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### CHROMA (1 components)

#### Chroma DB
**Description:** Chroma Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `allow_duplicates` (bool), `chroma_server_cors_allow_origins` (str), `chroma_server_grpc_port` (int), `chroma_server_host` (str), `chroma_server_http_port` (int), `chroma_server_ssl_enabled` (bool), `collection_name` (str), `limit` (int), `number_of_results` (int), `persist_directory` (str), `search_query` (query), `search_type` (str) [options: Similarity, MMR], `should_cache_vector_store` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### CLEANLAB (3 components)

#### Cleanlab Evaluator
**Description:** Evaluates any LLM response using Cleanlab and outputs trust score and explanation.
**Inputs:** `api_key` (str), `model` (str) [options: gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, o4-mini, o3, gpt-4.5-preview, gpt-4o-mini, gpt-4o, o3-mini, o1, o1-mini, gpt-4, gpt-3.5-turbo-16k, claude-3.7-sonnet, claude-3.5-sonnet-v2, claude-3.5-sonnet, claude-3.5-haiku, claude-3-haiku, nova-micro, nova-lite, nova-pro], `prompt` (str), `quality_preset` (str) [options: base, low, medium, high, best], `response` (str), `system_prompt` (str)
**Outputs:** `response_passthrough` (Message), `score` (Message), `explanation` (Message)

#### Cleanlab RAG Evaluator
**Description:** Evaluates context, query, and response from a RAG pipeline using Cleanlab and outputs trust metrics.
**Inputs:** `api_key` (str), `context` (str), `model` (str) [options: gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, o4-mini, o3, gpt-4.5-preview, gpt-4o-mini, gpt-4o, o3-mini, o1, o1-mini, gpt-4, gpt-3.5-turbo-16k, claude-3.7-sonnet, claude-3.5-sonnet-v2, claude-3.5-sonnet, claude-3.5-haiku, claude-3-haiku, nova-micro, nova-lite, nova-pro], `quality_preset` (str) [options: base, low, medium], `query` (str), `response` (str), `run_context_sufficiency` (bool), `run_query_ease` (bool), `run_response_groundedness` (bool), `run_response_helpfulness` (bool)
**Outputs:** `response_passthrough` (Message), `trust_score` (Message), `trust_explanation` (Message), `other_scores` (Message), `evaluation_summary` (Message)

#### Cleanlab Remediator
**Description:** Remediates an untrustworthy response based on trust score from the Cleanlab Evaluator, score threshold, and message handling settings.
**Inputs:** `score` (other), `explanation` (str), `fallback_text` (prompt), `response` (str), `show_untrustworthy_response` (bool), `threshold` (float), `untrustworthy_warning_text` (prompt)
**Outputs:** `remediated_response` (Message)

### CLICKHOUSE (1 components)

#### Clickhouse
**Description:** Clickhouse Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `database` (str), `host` (str), `index_param` (str), `index_query_params` (dict), `index_type` (str) [options: annoy, vector_similarity], `metric` (str) [options: angular, euclidean, manhattan, hamming, dot], `number_of_results` (int), `password` (str), `port` (int), `score_threshold` (float), `search_query` (query), `secure` (bool), `should_cache_vector_store` (bool), `table` (str), `username` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### CLOUDFLARE (1 components)

#### Cloudflare Workers AI Embeddings
**Description:** Generate embeddings using Cloudflare Workers AI models.
**Inputs:** `account_id` (str), `api_base_url` (str), `api_token` (str), `batch_size` (int), `headers` (dict), `model_name` (str), `strip_new_lines` (bool)
**Outputs:** `embeddings` (Message)

### COHERE (3 components)

#### Cohere Embeddings
**Description:** Generate embeddings using Cohere models.
**Inputs:** `api_key` (str), `max_retries` (int), `model_name` (str) [options: embed-english-v2.0, embed-multilingual-v2.0, embed-english-light-v2.0, embed-multilingual-light-v2.0], `request_timeout` (float), `truncate` (str), `user_agent` (str)
**Outputs:** `embeddings` (Message)

#### Cohere Language Models
**Description:** Generate text using Cohere LLMs.
**Inputs:** `cohere_api_key` (str), `input_value` (str), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Cohere Rerank
**Description:** Rerank documents using the Cohere API.
**Inputs:** `search_results` (other), `api_key` (str), `model` (str) [options: rerank-english-v3.0, rerank-multilingual-v3.0, rerank-english-v2.0, rerank-multilingual-v2.0], `search_query` (str), `top_n` (int)
**Outputs:** `reranked_documents` (Message)

### COMPOSIO (14 components)

#### Composio Tools
**Description:** Use Composio toolset to run actions with your agent
**Inputs:** `actions` (sortableList), `api_key` (str), `entity_id` (str), `tool_name` (connect)
**Outputs:** `tools` (Message)

#### Dropbox
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### GitHub
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Gmail
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Google Calendar
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Google Meet
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Linear
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Outlook
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Reddit
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Slack
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Slackbot
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Supabase
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Todoist
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

#### Youtube
**Description:** 
**Inputs:** `action_button` (sortableList), `api_key` (str), `auth_link` (auth), `entity_id` (str)
**Outputs:** `dataFrame` (Message)

### CONFLUENCE (1 components)

#### Confluence
**Description:** Confluence wiki collaboration platform
**Inputs:** `api_key` (str), `cloud` (bool), `content_format` (str) [options: body.editor, body.export_view, body.anonymous_export_view, body.storage, body.view], `max_pages` (int), `space_key` (str), `url` (str), `username` (str)
**Outputs:** `data` (Message)

### COUCHBASE (1 components)

#### Couchbase
**Description:** Couchbase Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `bucket_name` (str), `collection_name` (str), `couchbase_connection_string` (str), `couchbase_password` (str), `couchbase_username` (str), `index_name` (str), `number_of_results` (int), `scope_name` (str), `search_query` (query), `should_cache_vector_store` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### CREWAI (6 components)

#### CrewAI Agent
**Description:** Represents an agent of CrewAI.
**Inputs:** `llm` (other), `tools` (other), `allow_code_execution` (bool), `allow_delegation` (bool), `backstory` (str), `goal` (str), `kwargs` (dict), `memory` (bool), `role` (str), `verbose` (bool)
**Outputs:** `output` (Message)

#### Hierarchical Crew
**Description:** Represents a group of agents, defining how they should collaborate and the tasks they should perform.
**Inputs:** `agents` (other), `function_calling_llm` (other), `manager_agent` (other), `manager_llm` (other), `tasks` (other), `max_rpm` (int), `memory` (bool), `share_crew` (bool), `use_cache` (bool), `verbose` (int)
**Outputs:** `output` (Message)

#### Hierarchical Task
**Description:** Each task must have a description, an expected output and an agent responsible for execution.
**Inputs:** `tools` (other), `expected_output` (str), `task_description` (str)
**Outputs:** `task_output` (Message)

#### Sequential Crew
**Description:** Represents a group of agents with tasks that are executed sequentially.
**Inputs:** `function_calling_llm` (other), `tasks` (other), `max_rpm` (int), `memory` (bool), `share_crew` (bool), `use_cache` (bool), `verbose` (int)
**Outputs:** `output` (Message)

#### Sequential Task
**Description:** Each task must have a description, an expected output and an agent responsible for execution.
**Inputs:** `agent` (other), `task` (other), `tools` (other), `async_execution` (bool), `expected_output` (str), `task_description` (str)
**Outputs:** `task_output` (Message)

#### Sequential Task Agent
**Description:** Creates a CrewAI Task and its associated Agent.
**Inputs:** `llm` (other), `previous_task` (other), `tools` (other), `agent_kwargs` (dict), `allow_code_execution` (bool), `allow_delegation` (bool), `async_execution` (bool), `backstory` (str), `expected_output` (str), `goal` (str), `memory` (bool), `role` (str), `task_description` (str), `verbose` (bool)
**Outputs:** `task_output` (Message)

### CUSTOM_COMPONENT (1 components)

#### Custom Component
**Description:** Use as a template to create your own component.
**Inputs:** `input_value` (str)
**Outputs:** `output` (Message)

### DATA (11 components)

#### API Request
**Description:** Make HTTP requests using URL or cURL commands.
**Inputs:** `query_params` (other), `body` (table), `curl_input` (str), `follow_redirects` (bool), `headers` (table), `include_httpx_metadata` (bool), `method` (str) [options: GET, POST, PATCH, PUT, DELETE], `mode` (tab) [options: URL, cURL], `save_to_file` (bool), `timeout` (int), `url_input` (str)
**Outputs:** `data` (Message)

#### Load CSV
**Description:** Load a CSV file, CSV from a file path, or a valid CSV string and convert it to a list of Data
**Inputs:** `csv_file` (file), `csv_path` (str), `csv_string` (str), `text_key` (str)
**Outputs:** `data_list` (Message)

#### Directory
**Description:** Recursively load files from a directory.
**Inputs:** `depth` (int), `load_hidden` (bool), `max_concurrency` (int), `path` (str), `recursive` (bool), `silent_errors` (bool), `types` (str) [options: csv, json, pdf, txt, md, mdx, yaml, yml, xml, html, htm, docx, py, sh, sql, js, ts, tsx], `use_multithreading` (bool)
**Outputs:** `dataframe` (Message)

#### File
**Description:** Loads content from one or more files.
**Inputs:** `file_path` (other), `path` (file), `advanced_mode` (bool), `concurrency_multithreading` (int), `delete_server_file_after_processing` (bool), `doc_key` (str), `ignore_unspecified_files` (bool), `ignore_unsupported_extensions` (bool), `markdown` (bool), `md_image_placeholder` (str), `md_page_break_placeholder` (str), `ocr_engine` (str) [options: None, easyocr], `pipeline` (str) [options: standard, vlm], `separator` (str), `silent_errors` (bool), `use_multithreading` (bool)
**Outputs:** `message` (Message)

#### Load JSON
**Description:** Convert a JSON file, JSON from a file path, or a JSON string to a Data object or a list of Data objects
**Inputs:** `json_file` (file), `json_path` (str), `json_string` (str)
**Outputs:** `data` (Message)

#### News Search
**Description:** Searches Google News via RSS. Returns clean article data.
**Inputs:** `ceid` (str), `gl` (str), `hl` (str), `location` (str), `query` (str), `timeout` (int), `topic` (str)
**Outputs:** `articles` (Message)

#### RSS Reader
**Description:** Fetches and parses an RSS feed.
**Inputs:** `rss_url` (str), `timeout` (int)
**Outputs:** `articles` (Message)

#### SQL Database
**Description:** Executes SQL queries on SQLAlchemy-compatible databases.
**Inputs:** `add_error` (bool), `database_url` (str), `include_columns` (bool), `query` (str)
**Outputs:** `run_sql_query` (Message)

#### URL
**Description:** Fetch content from one or more web pages, following links recursively.
**Inputs:** `autoset_encoding` (bool), `check_response_status` (bool), `continue_on_failure` (bool), `filter_text_html` (bool), `format` (str) [options: Text, HTML], `headers` (table), `max_depth` (slider), `prevent_outside` (bool), `timeout` (int), `urls` (str), `use_async` (bool)
**Outputs:** `page_results` (Message), `raw_results` (Message)

#### Web Search
**Description:** Performs a basic DuckDuckGo search (HTML scraping). May be subject to rate limits.
**Inputs:** `query` (str), `timeout` (int)
**Outputs:** `results` (Message)

#### Webhook
**Description:** 
**Inputs:** `curl` (str), `data` (str), `endpoint` (str)
**Outputs:** `output_data` (Message)

### DATASTAX (16 components)

#### Astra Assistant Agent
**Description:** Manages Assistant Interactions
**Inputs:** `file` (file), `input_tools` (other), `env_set` (str), `input_assistant_id` (str), `input_thread_id` (str), `instructions` (str), `model_name` (str) [options: 1024-x-1024/50-steps/bedrock/amazon.nova-canvas-v1:0, 1024-x-1024/50-steps/stability.stable-diffusion-xl-v1, 1024-x-1024/dall-e-2, 1024-x-1024/max-steps/stability.stable-diffusion-xl-v1, 256-x-256/dall-e-2, 512-x-512/50-steps/stability.stable-diffusion-xl-v0, 512-x-512/dall-e-2, 512-x-512/max-steps/stability.stable-diffusion-xl-v0, ai21.j2-mid-v1, ai21.j2-ultra-v1, ai21.jamba-1-5-large-v1:0, ai21.jamba-1-5-mini-v1:0, ai21.jamba-instruct-v1:0, aiml/dall-e-2, aiml/dall-e-3, aiml/flux-pro, aiml/flux-pro/v1.1, aiml/flux-pro/v1.1-ultra, aiml/flux-realism, aiml/flux/dev, aiml/flux/kontext-max/text-to-image, aiml/flux/kontext-pro/text-to-image, aiml/flux/schnell, amazon.nova-lite-v1:0, amazon.nova-micro-v1:0, amazon.nova-pro-v1:0, amazon.rerank-v1:0, amazon.titan-embed-image-v1, amazon.titan-embed-text-v1, amazon.titan-embed-text-v2:0, twelvelabs.marengo-embed-2-7-v1:0, us.twelvelabs.marengo-embed-2-7-v1:0, eu.twelvelabs.marengo-embed-2-7-v1:0, twelvelabs.pegasus-1-2-v1:0, us.twelvelabs.pegasus-1-2-v1:0, eu.twelvelabs.pegasus-1-2-v1:0, amazon.titan-text-express-v1, amazon.titan-text-lite-v1, amazon.titan-text-premier-v1:0, anthropic.claude-3-5-haiku-20241022-v1:0, anthropic.claude-haiku-4-5-20251001-v1:0, anthropic.claude-haiku-4-5@20251001, anthropic.claude-3-5-sonnet-20240620-v1:0, anthropic.claude-3-5-sonnet-20241022-v2:0, anthropic.claude-3-7-sonnet-20250219-v1:0, anthropic.claude-3-haiku-20240307-v1:0, anthropic.claude-3-opus-20240229-v1:0, anthropic.claude-3-sonnet-20240229-v1:0, anthropic.claude-instant-v1, anthropic.claude-opus-4-1-20250805-v1:0, anthropic.claude-opus-4-20250514-v1:0, anthropic.claude-sonnet-4-20250514-v1:0, anthropic.claude-v1, anthropic.claude-v2:1, anyscale/HuggingFaceH4/zephyr-7b-beta, anyscale/codellama/CodeLlama-34b-Instruct-hf, anyscale/codellama/CodeLlama-70b-Instruct-hf, anyscale/google/gemma-7b-it, anyscale/meta-llama/Llama-2-13b-chat-hf, anyscale/meta-llama/Llama-2-70b-chat-hf, anyscale/meta-llama/Llama-2-7b-chat-hf, anyscale/meta-llama/Meta-Llama-3-70B-Instruct, anyscale/meta-llama/Meta-Llama-3-8B-Instruct, anyscale/mistralai/Mistral-7B-Instruct-v0.1, anyscale/mistralai/Mixtral-8x22B-Instruct-v0.1, anyscale/mistralai/Mixtral-8x7B-Instruct-v0.1, apac.amazon.nova-lite-v1:0, apac.amazon.nova-micro-v1:0, apac.amazon.nova-pro-v1:0, apac.anthropic.claude-3-5-sonnet-20240620-v1:0, apac.anthropic.claude-3-5-sonnet-20241022-v2:0, apac.anthropic.claude-3-haiku-20240307-v1:0, apac.anthropic.claude-haiku-4-5-20251001-v1:0, apac.anthropic.claude-3-sonnet-20240229-v1:0, apac.anthropic.claude-sonnet-4-20250514-v1:0, assemblyai/best, assemblyai/nano, au.anthropic.claude-sonnet-4-5-20250929-v1:0, azure/ada, azure/codex-mini, azure/command-r-plus, azure/computer-use-preview, azure/eu/gpt-4o-2024-08-06, azure/eu/gpt-4o-2024-11-20, azure/eu/gpt-4o-mini-2024-07-18, azure/eu/gpt-4o-mini-realtime-preview-2024-12-17, azure/eu/gpt-4o-realtime-preview-2024-10-01, azure/eu/gpt-4o-realtime-preview-2024-12-17, azure/eu/o1-2024-12-17, azure/eu/o1-mini-2024-09-12, azure/eu/o1-preview-2024-09-12, azure/eu/o3-mini-2025-01-31, azure/global-standard/gpt-4o-2024-08-06, azure/global-standard/gpt-4o-2024-11-20, azure/global-standard/gpt-4o-mini, azure/global/gpt-4o-2024-08-06, azure/global/gpt-4o-2024-11-20, azure/gpt-3.5-turbo, azure/gpt-3.5-turbo-0125, azure/gpt-3.5-turbo-instruct-0914, azure/gpt-35-turbo, azure/gpt-35-turbo-0125, azure/gpt-35-turbo-0301, azure/gpt-35-turbo-0613, azure/gpt-35-turbo-1106, azure/gpt-35-turbo-16k, azure/gpt-35-turbo-16k-0613, azure/gpt-35-turbo-instruct, azure/gpt-35-turbo-instruct-0914, azure/gpt-4, azure/gpt-4-0125-preview, azure/gpt-4-0613, azure/gpt-4-1106-preview, azure/gpt-4-32k, azure/gpt-4-32k-0613, azure/gpt-4-turbo, azure/gpt-4-turbo-2024-04-09, azure/gpt-4-turbo-vision-preview, azure/gpt-4.1, azure/gpt-4.1-2025-04-14, azure/gpt-4.1-mini, azure/gpt-4.1-mini-2025-04-14, azure/gpt-4.1-nano, azure/gpt-4.1-nano-2025-04-14, azure/gpt-4.5-preview, azure/gpt-4o, azure/gpt-4o-2024-05-13, azure/gpt-4o-2024-08-06, azure/gpt-4o-2024-11-20, azure/gpt-4o-audio-preview-2024-12-17, azure/gpt-4o-mini, azure/gpt-4o-mini-2024-07-18, azure/gpt-4o-mini-audio-preview-2024-12-17, azure/gpt-4o-mini-realtime-preview-2024-12-17, azure/gpt-4o-mini-transcribe, azure/gpt-4o-mini-tts, azure/gpt-4o-realtime-preview-2024-10-01, azure/gpt-4o-realtime-preview-2024-12-17, azure/gpt-4o-transcribe, azure/gpt-5, azure/gpt-5-2025-08-07, azure/gpt-5-chat, azure/gpt-5-chat-latest, azure/gpt-5-codex, azure/gpt-5-mini, azure/gpt-5-mini-2025-08-07, azure/gpt-5-nano, azure/gpt-5-nano-2025-08-07, azure/gpt-image-1, azure/hd/1024-x-1024/dall-e-3, azure/hd/1024-x-1792/dall-e-3, azure/hd/1792-x-1024/dall-e-3, azure/high/1024-x-1024/gpt-image-1, azure/high/1024-x-1536/gpt-image-1, azure/high/1536-x-1024/gpt-image-1, azure/low/1024-x-1024/gpt-image-1, azure/low/1024-x-1536/gpt-image-1, azure/low/1536-x-1024/gpt-image-1, azure/medium/1024-x-1024/gpt-image-1, azure/medium/1024-x-1536/gpt-image-1, azure/medium/1536-x-1024/gpt-image-1, azure/mistral-large-2402, azure/mistral-large-latest, azure/o1, azure/o1-2024-12-17, azure/o1-mini, azure/o1-mini-2024-09-12, azure/o1-preview, azure/o1-preview-2024-09-12, azure/o3, azure/o3-2025-04-16, azure/o3-deep-research, azure/o3-mini, azure/o3-mini-2025-01-31, azure/o3-pro, azure/o3-pro-2025-06-10, azure/o4-mini, azure/o4-mini-2025-04-16, azure/standard/1024-x-1024/dall-e-2, azure/standard/1024-x-1024/dall-e-3, azure/standard/1024-x-1792/dall-e-3, azure/standard/1792-x-1024/dall-e-3, azure/text-embedding-3-large, azure/text-embedding-3-small, azure/text-embedding-ada-002, azure/speech/azure-tts, azure/speech/azure-tts-hd, azure/tts-1, azure/tts-1-hd, azure/us/gpt-4o-2024-08-06, azure/us/gpt-4o-2024-11-20, azure/us/gpt-4o-mini-2024-07-18, azure/us/gpt-4o-mini-realtime-preview-2024-12-17, azure/us/gpt-4o-realtime-preview-2024-10-01, azure/us/gpt-4o-realtime-preview-2024-12-17, azure/us/o1-2024-12-17, azure/us/o1-mini-2024-09-12, azure/us/o1-preview-2024-09-12, azure/us/o3-mini-2025-01-31, azure/whisper-1, azure_ai/Cohere-embed-v3-english, azure_ai/Cohere-embed-v3-multilingual, azure_ai/FLUX-1.1-pro, azure_ai/FLUX.1-Kontext-pro, azure_ai/Llama-3.2-11B-Vision-Instruct, azure_ai/Llama-3.2-90B-Vision-Instruct, azure_ai/Llama-3.3-70B-Instruct, azure_ai/Llama-4-Maverick-17B-128E-Instruct-FP8, azure_ai/Llama-4-Scout-17B-16E-Instruct, azure_ai/Meta-Llama-3-70B-Instruct, azure_ai/Meta-Llama-3.1-405B-Instruct, azure_ai/Meta-Llama-3.1-70B-Instruct, azure_ai/Meta-Llama-3.1-8B-Instruct, azure_ai/Phi-3-medium-128k-instruct, azure_ai/Phi-3-medium-4k-instruct, azure_ai/Phi-3-mini-128k-instruct, azure_ai/Phi-3-mini-4k-instruct, azure_ai/Phi-3-small-128k-instruct, azure_ai/Phi-3-small-8k-instruct, azure_ai/Phi-3.5-MoE-instruct, azure_ai/Phi-3.5-mini-instruct, azure_ai/Phi-3.5-vision-instruct, azure_ai/Phi-4, azure_ai/Phi-4-mini-instruct, azure_ai/Phi-4-multimodal-instruct, azure_ai/Phi-4-mini-reasoning, azure_ai/Phi-4-reasoning, azure_ai/mistral-document-ai-2505, azure_ai/MAI-DS-R1, azure_ai/cohere-rerank-v3-english, azure_ai/cohere-rerank-v3-multilingual, azure_ai/cohere-rerank-v3.5, azure_ai/deepseek-r1, azure_ai/deepseek-v3, azure_ai/deepseek-v3-0324, azure_ai/embed-v-4-0, azure_ai/global/grok-3, azure_ai/global/grok-3-mini, azure_ai/grok-3, azure_ai/grok-3-mini, azure_ai/grok-4, azure_ai/grok-4-fast-non-reasoning, azure_ai/grok-4-fast-reasoning, azure_ai/grok-code-fast-1, azure_ai/jais-30b-chat, azure_ai/jamba-instruct, azure_ai/ministral-3b, azure_ai/mistral-large, azure_ai/mistral-large-2407, azure_ai/mistral-large-latest, azure_ai/mistral-medium-2505, azure_ai/mistral-nemo, azure_ai/mistral-small, azure_ai/mistral-small-2503, babbage-002, bedrock/*/1-month-commitment/cohere.command-light-text-v14, bedrock/*/1-month-commitment/cohere.command-text-v14, bedrock/*/6-month-commitment/cohere.command-light-text-v14, bedrock/*/6-month-commitment/cohere.command-text-v14, bedrock/ap-northeast-1/1-month-commitment/anthropic.claude-instant-v1, bedrock/ap-northeast-1/1-month-commitment/anthropic.claude-v1, bedrock/ap-northeast-1/1-month-commitment/anthropic.claude-v2:1, bedrock/ap-northeast-1/6-month-commitment/anthropic.claude-instant-v1, bedrock/ap-northeast-1/6-month-commitment/anthropic.claude-v1, bedrock/ap-northeast-1/6-month-commitment/anthropic.claude-v2:1, bedrock/ap-northeast-1/anthropic.claude-instant-v1, bedrock/ap-northeast-1/anthropic.claude-v1, bedrock/ap-northeast-1/anthropic.claude-v2:1, bedrock/ap-south-1/meta.llama3-70b-instruct-v1:0, bedrock/ap-south-1/meta.llama3-8b-instruct-v1:0, bedrock/ca-central-1/meta.llama3-70b-instruct-v1:0, bedrock/ca-central-1/meta.llama3-8b-instruct-v1:0, bedrock/eu-central-1/1-month-commitment/anthropic.claude-instant-v1, bedrock/eu-central-1/1-month-commitment/anthropic.claude-v1, bedrock/eu-central-1/1-month-commitment/anthropic.claude-v2:1, bedrock/eu-central-1/6-month-commitment/anthropic.claude-instant-v1, bedrock/eu-central-1/6-month-commitment/anthropic.claude-v1, bedrock/eu-central-1/6-month-commitment/anthropic.claude-v2:1, bedrock/eu-central-1/anthropic.claude-instant-v1, bedrock/eu-central-1/anthropic.claude-v1, bedrock/eu-central-1/anthropic.claude-v2:1, bedrock/eu-west-1/meta.llama3-70b-instruct-v1:0, bedrock/eu-west-1/meta.llama3-8b-instruct-v1:0, bedrock/eu-west-2/meta.llama3-70b-instruct-v1:0, bedrock/eu-west-2/meta.llama3-8b-instruct-v1:0, bedrock/eu-west-3/mistral.mistral-7b-instruct-v0:2, bedrock/eu-west-3/mistral.mistral-large-2402-v1:0, bedrock/eu-west-3/mistral.mixtral-8x7b-instruct-v0:1, bedrock/invoke/anthropic.claude-3-5-sonnet-20240620-v1:0, bedrock/sa-east-1/meta.llama3-70b-instruct-v1:0, bedrock/sa-east-1/meta.llama3-8b-instruct-v1:0, bedrock/us-east-1/1-month-commitment/anthropic.claude-instant-v1, bedrock/us-east-1/1-month-commitment/anthropic.claude-v1, bedrock/us-east-1/1-month-commitment/anthropic.claude-v2:1, bedrock/us-east-1/6-month-commitment/anthropic.claude-instant-v1, bedrock/us-east-1/6-month-commitment/anthropic.claude-v1, bedrock/us-east-1/6-month-commitment/anthropic.claude-v2:1, bedrock/us-east-1/anthropic.claude-instant-v1, bedrock/us-east-1/anthropic.claude-v1, bedrock/us-east-1/anthropic.claude-v2:1, bedrock/us-east-1/meta.llama3-70b-instruct-v1:0, bedrock/us-east-1/meta.llama3-8b-instruct-v1:0, bedrock/us-east-1/mistral.mistral-7b-instruct-v0:2, bedrock/us-east-1/mistral.mistral-large-2402-v1:0, bedrock/us-east-1/mistral.mixtral-8x7b-instruct-v0:1, bedrock/us-gov-east-1/amazon.nova-pro-v1:0, bedrock/us-gov-east-1/amazon.titan-embed-text-v1, bedrock/us-gov-east-1/amazon.titan-embed-text-v2:0, bedrock/us-gov-east-1/amazon.titan-text-express-v1, bedrock/us-gov-east-1/amazon.titan-text-lite-v1, bedrock/us-gov-east-1/amazon.titan-text-premier-v1:0, bedrock/us-gov-east-1/anthropic.claude-3-5-sonnet-20240620-v1:0, bedrock/us-gov-east-1/anthropic.claude-3-haiku-20240307-v1:0, bedrock/us-gov-east-1/meta.llama3-70b-instruct-v1:0, bedrock/us-gov-east-1/meta.llama3-8b-instruct-v1:0, bedrock/us-gov-west-1/amazon.nova-pro-v1:0, bedrock/us-gov-west-1/amazon.titan-embed-text-v1, bedrock/us-gov-west-1/amazon.titan-embed-text-v2:0, bedrock/us-gov-west-1/amazon.titan-text-express-v1, bedrock/us-gov-west-1/amazon.titan-text-lite-v1, bedrock/us-gov-west-1/amazon.titan-text-premier-v1:0, bedrock/us-gov-west-1/anthropic.claude-3-5-sonnet-20240620-v1:0, bedrock/us-gov-west-1/anthropic.claude-3-haiku-20240307-v1:0, bedrock/us-gov-west-1/meta.llama3-70b-instruct-v1:0, bedrock/us-gov-west-1/meta.llama3-8b-instruct-v1:0, bedrock/us-west-1/meta.llama3-70b-instruct-v1:0, bedrock/us-west-1/meta.llama3-8b-instruct-v1:0, bedrock/us-west-2/1-month-commitment/anthropic.claude-instant-v1, bedrock/us-west-2/1-month-commitment/anthropic.claude-v1, bedrock/us-west-2/1-month-commitment/anthropic.claude-v2:1, bedrock/us-west-2/6-month-commitment/anthropic.claude-instant-v1, bedrock/us-west-2/6-month-commitment/anthropic.claude-v1, bedrock/us-west-2/6-month-commitment/anthropic.claude-v2:1, bedrock/us-west-2/anthropic.claude-instant-v1, bedrock/us-west-2/anthropic.claude-v1, bedrock/us-west-2/anthropic.claude-v2:1, bedrock/us-west-2/mistral.mistral-7b-instruct-v0:2, bedrock/us-west-2/mistral.mistral-large-2402-v1:0, bedrock/us-west-2/mistral.mixtral-8x7b-instruct-v0:1, bedrock/us.anthropic.claude-3-5-haiku-20241022-v1:0, cerebras/llama-3.3-70b, cerebras/llama3.1-70b, cerebras/llama3.1-8b, cerebras/openai/gpt-oss-120b, cerebras/qwen-3-32b, chat-bison, chat-bison-32k, chat-bison-32k@002, chat-bison@001, chat-bison@002, chatdolphin, chatgpt-4o-latest, claude-3-5-haiku-20241022, claude-3-5-haiku-latest, claude-haiku-4-5-20251001, claude-haiku-4-5, claude-3-5-sonnet-20240620, claude-3-5-sonnet-20241022, claude-3-5-sonnet-latest, claude-3-7-sonnet-20250219, claude-3-7-sonnet-latest, claude-3-haiku-20240307, claude-3-opus-20240229, claude-3-opus-latest, claude-4-opus-20250514, claude-4-sonnet-20250514, claude-sonnet-4-5, claude-sonnet-4-5-20250929, claude-opus-4-1, claude-opus-4-1-20250805, claude-opus-4-20250514, claude-sonnet-4-20250514, cloudflare/@cf/meta/llama-2-7b-chat-fp16, cloudflare/@cf/meta/llama-2-7b-chat-int8, cloudflare/@cf/mistral/mistral-7b-instruct-v0.1, cloudflare/@hf/thebloke/codellama-7b-instruct-awq, code-bison, code-bison-32k@002, code-bison32k, code-bison@001, code-bison@002, code-gecko, code-gecko-latest, code-gecko@001, code-gecko@002, codechat-bison, codechat-bison-32k, codechat-bison-32k@002, codechat-bison@001, codechat-bison@002, codechat-bison@latest, codestral/codestral-2405, codestral/codestral-latest, codex-mini-latest, cohere.command-light-text-v14, cohere.command-r-plus-v1:0, cohere.command-r-v1:0, cohere.command-text-v14, cohere.embed-english-v3, cohere.embed-multilingual-v3, cohere.embed-v4:0, cohere.rerank-v3-5:0, command, command-a-03-2025, command-light, command-nightly, command-r, command-r-08-2024, command-r-plus, command-r-plus-08-2024, command-r7b-12-2024, computer-use-preview, deepseek-chat, deepseek-reasoner, dashscope/qwen-coder, dashscope/qwen-flash, dashscope/qwen-flash-2025-07-28, dashscope/qwen-max, dashscope/qwen-plus, dashscope/qwen-plus-2025-01-25, dashscope/qwen-plus-2025-04-28, dashscope/qwen-plus-2025-07-14, dashscope/qwen-plus-2025-07-28, dashscope/qwen-plus-2025-09-11, dashscope/qwen-plus-latest, dashscope/qwen-turbo, dashscope/qwen-turbo-2024-11-01, dashscope/qwen-turbo-2025-04-28, dashscope/qwen-turbo-latest, dashscope/qwen3-30b-a3b, dashscope/qwen3-coder-flash, dashscope/qwen3-coder-flash-2025-07-28, dashscope/qwen3-coder-plus, dashscope/qwen3-coder-plus-2025-07-22, dashscope/qwen3-max-preview, dashscope/qwq-plus, databricks/databricks-bge-large-en, databricks/databricks-claude-3-7-sonnet, databricks/databricks-gte-large-en, databricks/databricks-llama-2-70b-chat, databricks/databricks-llama-4-maverick, databricks/databricks-meta-llama-3-1-405b-instruct, databricks/databricks-meta-llama-3-3-70b-instruct, databricks/databricks-meta-llama-3-70b-instruct, databricks/databricks-mixtral-8x7b-instruct, databricks/databricks-mpt-30b-instruct, databricks/databricks-mpt-7b-instruct, davinci-002, deepgram/base, deepgram/base-conversationalai, deepgram/base-finance, deepgram/base-general, deepgram/base-meeting, deepgram/base-phonecall, deepgram/base-video, deepgram/base-voicemail, deepgram/enhanced, deepgram/enhanced-finance, deepgram/enhanced-general, deepgram/enhanced-meeting, deepgram/enhanced-phonecall, deepgram/nova, deepgram/nova-2, deepgram/nova-2-atc, deepgram/nova-2-automotive, deepgram/nova-2-conversationalai, deepgram/nova-2-drivethru, deepgram/nova-2-finance, deepgram/nova-2-general, deepgram/nova-2-meeting, deepgram/nova-2-phonecall, deepgram/nova-2-video, deepgram/nova-2-voicemail, deepgram/nova-3, deepgram/nova-3-general, deepgram/nova-3-medical, deepgram/nova-general, deepgram/nova-phonecall, deepgram/whisper, deepgram/whisper-base, deepgram/whisper-large, deepgram/whisper-medium, deepgram/whisper-small, deepgram/whisper-tiny, deepinfra/Gryphe/MythoMax-L2-13b, deepinfra/NousResearch/Hermes-3-Llama-3.1-405B, deepinfra/NousResearch/Hermes-3-Llama-3.1-70B, deepinfra/Qwen/QwQ-32B, deepinfra/Qwen/Qwen2.5-72B-Instruct, deepinfra/Qwen/Qwen2.5-7B-Instruct, deepinfra/Qwen/Qwen2.5-VL-32B-Instruct, deepinfra/Qwen/Qwen3-14B, deepinfra/Qwen/Qwen3-235B-A22B, deepinfra/Qwen/Qwen3-235B-A22B-Instruct-2507, deepinfra/Qwen/Qwen3-235B-A22B-Thinking-2507, deepinfra/Qwen/Qwen3-30B-A3B, deepinfra/Qwen/Qwen3-32B, deepinfra/Qwen/Qwen3-Coder-480B-A35B-Instruct, deepinfra/Qwen/Qwen3-Coder-480B-A35B-Instruct-Turbo, deepinfra/Qwen/Qwen3-Next-80B-A3B-Instruct, deepinfra/Qwen/Qwen3-Next-80B-A3B-Thinking, deepinfra/Sao10K/L3-8B-Lunaris-v1-Turbo, deepinfra/Sao10K/L3.1-70B-Euryale-v2.2, deepinfra/Sao10K/L3.3-70B-Euryale-v2.3, deepinfra/allenai/olmOCR-7B-0725-FP8, deepinfra/anthropic/claude-3-7-sonnet-latest, deepinfra/anthropic/claude-4-opus, deepinfra/anthropic/claude-4-sonnet, deepinfra/deepseek-ai/DeepSeek-R1, deepinfra/deepseek-ai/DeepSeek-R1-0528, deepinfra/deepseek-ai/DeepSeek-R1-0528-Turbo, deepinfra/deepseek-ai/DeepSeek-R1-Distill-Llama-70B, deepinfra/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, deepinfra/deepseek-ai/DeepSeek-R1-Turbo, deepinfra/deepseek-ai/DeepSeek-V3, deepinfra/deepseek-ai/DeepSeek-V3-0324, deepinfra/deepseek-ai/DeepSeek-V3.1, deepinfra/deepseek-ai/DeepSeek-V3.1-Terminus, deepinfra/google/gemini-2.0-flash-001, deepinfra/google/gemini-2.5-flash, deepinfra/google/gemini-2.5-pro, deepinfra/google/gemma-3-12b-it, deepinfra/google/gemma-3-27b-it, deepinfra/google/gemma-3-4b-it, deepinfra/meta-llama/Llama-3.2-11B-Vision-Instruct, deepinfra/meta-llama/Llama-3.2-3B-Instruct, deepinfra/meta-llama/Llama-3.3-70B-Instruct, deepinfra/meta-llama/Llama-3.3-70B-Instruct-Turbo, deepinfra/meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8, deepinfra/meta-llama/Llama-4-Scout-17B-16E-Instruct, deepinfra/meta-llama/Llama-Guard-3-8B, deepinfra/meta-llama/Llama-Guard-4-12B, deepinfra/meta-llama/Meta-Llama-3-8B-Instruct, deepinfra/meta-llama/Meta-Llama-3.1-70B-Instruct, deepinfra/meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo, deepinfra/meta-llama/Meta-Llama-3.1-8B-Instruct, deepinfra/meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo, deepinfra/microsoft/WizardLM-2-8x22B, deepinfra/microsoft/phi-4, deepinfra/mistralai/Mistral-Nemo-Instruct-2407, deepinfra/mistralai/Mistral-Small-24B-Instruct-2501, deepinfra/mistralai/Mistral-Small-3.2-24B-Instruct-2506, deepinfra/mistralai/Mixtral-8x7B-Instruct-v0.1, deepinfra/moonshotai/Kimi-K2-Instruct, deepinfra/moonshotai/Kimi-K2-Instruct-0905, deepinfra/nvidia/Llama-3.1-Nemotron-70B-Instruct, deepinfra/nvidia/Llama-3.3-Nemotron-Super-49B-v1.5, deepinfra/nvidia/NVIDIA-Nemotron-Nano-9B-v2, deepinfra/openai/gpt-oss-120b, deepinfra/openai/gpt-oss-20b, deepinfra/zai-org/GLM-4.5, deepseek/deepseek-chat, deepseek/deepseek-coder, deepseek/deepseek-r1, deepseek/deepseek-reasoner, deepseek/deepseek-v3, deepseek.v3-v1:0, dolphin, doubao-embedding, doubao-embedding-large, doubao-embedding-large-text-240915, doubao-embedding-large-text-250515, doubao-embedding-text-240715, elevenlabs/scribe_v1, elevenlabs/scribe_v1_experimental, embed-english-light-v2.0, embed-english-light-v3.0, embed-english-v2.0, embed-english-v3.0, embed-multilingual-v2.0, embed-multilingual-v3.0, eu.amazon.nova-lite-v1:0, eu.amazon.nova-micro-v1:0, eu.amazon.nova-pro-v1:0, eu.anthropic.claude-3-5-haiku-20241022-v1:0, eu.anthropic.claude-haiku-4-5-20251001-v1:0, eu.anthropic.claude-3-5-sonnet-20240620-v1:0, eu.anthropic.claude-3-5-sonnet-20241022-v2:0, eu.anthropic.claude-3-7-sonnet-20250219-v1:0, eu.anthropic.claude-3-haiku-20240307-v1:0, eu.anthropic.claude-3-opus-20240229-v1:0, eu.anthropic.claude-3-sonnet-20240229-v1:0, eu.anthropic.claude-opus-4-1-20250805-v1:0, eu.anthropic.claude-opus-4-20250514-v1:0, eu.anthropic.claude-sonnet-4-20250514-v1:0, eu.anthropic.claude-sonnet-4-5-20250929-v1:0, eu.meta.llama3-2-1b-instruct-v1:0, eu.meta.llama3-2-3b-instruct-v1:0, eu.mistral.pixtral-large-2502-v1:0, featherless_ai/featherless-ai/Qwerky-72B, featherless_ai/featherless-ai/Qwerky-QwQ-32B, fireworks-ai-4.1b-to-16b, fireworks-ai-56b-to-176b, fireworks-ai-above-16b, fireworks-ai-default, fireworks-ai-embedding-150m-to-350m, fireworks-ai-embedding-up-to-150m, fireworks-ai-moe-up-to-56b, fireworks-ai-up-to-4b, fireworks_ai/WhereIsAI/UAE-Large-V1, fireworks_ai/accounts/fireworks/models/deepseek-coder-v2-instruct, fireworks_ai/accounts/fireworks/models/deepseek-r1, fireworks_ai/accounts/fireworks/models/deepseek-r1-0528, fireworks_ai/accounts/fireworks/models/deepseek-r1-basic, fireworks_ai/accounts/fireworks/models/deepseek-v3, fireworks_ai/accounts/fireworks/models/deepseek-v3-0324, fireworks_ai/accounts/fireworks/models/deepseek-v3p1, fireworks_ai/accounts/fireworks/models/firefunction-v2, fireworks_ai/accounts/fireworks/models/glm-4p5, fireworks_ai/accounts/fireworks/models/glm-4p5-air, fireworks_ai/accounts/fireworks/models/gpt-oss-120b, fireworks_ai/accounts/fireworks/models/gpt-oss-20b, fireworks_ai/accounts/fireworks/models/kimi-k2-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p1-405b-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p1-8b-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p2-11b-vision-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p2-1b-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p2-3b-instruct, fireworks_ai/accounts/fireworks/models/llama-v3p2-90b-vision-instruct, fireworks_ai/accounts/fireworks/models/llama4-maverick-instruct-basic, fireworks_ai/accounts/fireworks/models/llama4-scout-instruct-basic, fireworks_ai/accounts/fireworks/models/mixtral-8x22b-instruct-hf, fireworks_ai/accounts/fireworks/models/qwen2-72b-instruct, fireworks_ai/accounts/fireworks/models/qwen2p5-coder-32b-instruct, fireworks_ai/accounts/fireworks/models/yi-large, fireworks_ai/nomic-ai/nomic-embed-text-v1, fireworks_ai/nomic-ai/nomic-embed-text-v1.5, fireworks_ai/thenlper/gte-base, fireworks_ai/thenlper/gte-large, friendliai/meta-llama-3.1-70b-instruct, friendliai/meta-llama-3.1-8b-instruct, ft:babbage-002, ft:davinci-002, ft:gpt-3.5-turbo, ft:gpt-3.5-turbo-0125, ft:gpt-3.5-turbo-0613, ft:gpt-3.5-turbo-1106, ft:gpt-4-0613, ft:gpt-4o-2024-08-06, ft:gpt-4o-2024-11-20, ft:gpt-4o-mini-2024-07-18, gemini-1.0-pro, gemini-1.0-pro-001, gemini-1.0-pro-002, gemini-1.0-pro-vision, gemini-1.0-pro-vision-001, gemini-1.0-ultra, gemini-1.0-ultra-001, gemini-1.5-flash, gemini-1.5-flash-001, gemini-1.5-flash-002, gemini-1.5-flash-exp-0827, gemini-1.5-flash-preview-0514, gemini-1.5-pro, gemini-1.5-pro-001, gemini-1.5-pro-002, gemini-1.5-pro-preview-0215, gemini-1.5-pro-preview-0409, gemini-1.5-pro-preview-0514, gemini-2.0-flash, gemini-2.0-flash-001, gemini-2.0-flash-exp, gemini-2.0-flash-lite, gemini-2.0-flash-lite-001, gemini-2.0-flash-live-preview-04-09, gemini-2.0-flash-preview-image-generation, gemini-2.0-flash-thinking-exp, gemini-2.0-flash-thinking-exp-01-21, gemini-2.0-pro-exp-02-05, gemini-2.5-flash, gemini-2.5-flash-image, gemini-2.5-flash-image-preview, gemini-2.5-flash-lite, gemini-2.5-flash-lite-preview-09-2025, gemini-2.5-flash-preview-09-2025, gemini-2.5-flash-lite-preview-06-17, gemini-2.5-flash-preview-04-17, gemini-2.5-flash-preview-05-20, gemini-2.5-pro, gemini-2.5-pro-exp-03-25, gemini-2.5-pro-preview-03-25, gemini-2.5-pro-preview-05-06, gemini-2.5-pro-preview-06-05, gemini-2.5-pro-preview-tts, gemini-embedding-001, gemini-flash-experimental, gemini-pro, gemini-pro-experimental, gemini-pro-vision, gemini/gemini-1.5-flash, gemini/gemini-1.5-flash-001, gemini/gemini-1.5-flash-002, gemini/gemini-1.5-flash-8b, gemini/gemini-1.5-flash-8b-exp-0827, gemini/gemini-1.5-flash-8b-exp-0924, gemini/gemini-1.5-flash-exp-0827, gemini/gemini-1.5-flash-latest, gemini/gemini-1.5-pro, gemini/gemini-1.5-pro-001, gemini/gemini-1.5-pro-002, gemini/gemini-1.5-pro-exp-0801, gemini/gemini-1.5-pro-exp-0827, gemini/gemini-1.5-pro-latest, gemini/gemini-2.0-flash, gemini/gemini-2.0-flash-001, gemini/gemini-2.0-flash-exp, gemini/gemini-2.0-flash-lite, gemini/gemini-2.0-flash-lite-preview-02-05, gemini/gemini-2.0-flash-live-001, gemini/gemini-2.0-flash-preview-image-generation, gemini/gemini-2.0-flash-thinking-exp, gemini/gemini-2.0-flash-thinking-exp-01-21, gemini/gemini-2.0-pro-exp-02-05, gemini/gemini-2.5-flash, gemini/gemini-2.5-flash-image, gemini/gemini-2.5-flash-image-preview, gemini/gemini-2.5-flash-lite, gemini/gemini-2.5-flash-lite-preview-09-2025, gemini/gemini-2.5-flash-preview-09-2025, gemini/gemini-flash-latest, gemini/gemini-flash-lite-latest, gemini/gemini-2.5-flash-lite-preview-06-17, gemini/gemini-2.5-flash-preview-04-17, gemini/gemini-2.5-flash-preview-05-20, gemini/gemini-2.5-flash-preview-tts, gemini/gemini-2.5-pro, gemini/gemini-2.5-pro-exp-03-25, gemini/gemini-2.5-pro-preview-03-25, gemini/gemini-2.5-pro-preview-05-06, gemini/gemini-2.5-pro-preview-06-05, gemini/gemini-2.5-pro-preview-tts, gemini/gemini-exp-1114, gemini/gemini-exp-1206, gemini/gemini-gemma-2-27b-it, gemini/gemini-gemma-2-9b-it, gemini/gemini-pro, gemini/gemini-pro-vision, gemini/gemma-3-27b-it, gemini/imagen-3.0-fast-generate-001, gemini/imagen-3.0-generate-001, gemini/imagen-3.0-generate-002, gemini/imagen-4.0-fast-generate-001, gemini/imagen-4.0-generate-001, gemini/imagen-4.0-ultra-generate-001, gemini/learnlm-1.5-pro-experimental, gemini/veo-2.0-generate-001, gemini/veo-3.0-fast-generate-preview, gemini/veo-3.0-generate-preview, global.anthropic.claude-sonnet-4-5-20250929-v1:0, global.anthropic.claude-sonnet-4-20250514-v1:0, global.anthropic.claude-haiku-4-5-20251001-v1:0, gpt-3.5-turbo, gpt-3.5-turbo-0125, gpt-3.5-turbo-0301, gpt-3.5-turbo-0613, gpt-3.5-turbo-1106, gpt-3.5-turbo-16k, gpt-3.5-turbo-16k-0613, gpt-3.5-turbo-instruct, gpt-3.5-turbo-instruct-0914, gpt-4, gpt-4-0125-preview, gpt-4-0314, gpt-4-0613, gpt-4-1106-preview, gpt-4-1106-vision-preview, gpt-4-32k, gpt-4-32k-0314, gpt-4-32k-0613, gpt-4-turbo, gpt-4-turbo-2024-04-09, gpt-4-turbo-preview, gpt-4-vision-preview, gpt-4.1, gpt-4.1-2025-04-14, gpt-4.1-mini, gpt-4.1-mini-2025-04-14, gpt-4.1-nano, gpt-4.1-nano-2025-04-14, gpt-4.5-preview, gpt-4.5-preview-2025-02-27, gpt-4o, gpt-4o-2024-05-13, gpt-4o-2024-08-06, gpt-4o-2024-11-20, gpt-4o-audio-preview, gpt-4o-audio-preview-2024-10-01, gpt-4o-audio-preview-2024-12-17, gpt-4o-audio-preview-2025-06-03, gpt-4o-mini, gpt-4o-mini-2024-07-18, gpt-4o-mini-audio-preview, gpt-4o-mini-audio-preview-2024-12-17, gpt-4o-mini-realtime-preview, gpt-4o-mini-realtime-preview-2024-12-17, gpt-4o-mini-search-preview, gpt-4o-mini-search-preview-2025-03-11, gpt-4o-mini-transcribe, gpt-4o-mini-tts, gpt-4o-realtime-preview, gpt-4o-realtime-preview-2024-10-01, gpt-4o-realtime-preview-2024-12-17, gpt-4o-realtime-preview-2025-06-03, gpt-4o-search-preview, gpt-4o-search-preview-2025-03-11, gpt-4o-transcribe, gpt-5, gpt-5-pro, gpt-5-pro-2025-10-06, gpt-5-2025-08-07, gpt-5-chat, gpt-5-chat-latest, gpt-5-codex, gpt-5-mini, gpt-5-mini-2025-08-07, gpt-5-nano, gpt-5-nano-2025-08-07, gpt-image-1, gpt-image-1-mini, gpt-realtime, gpt-realtime-mini, gpt-realtime-2025-08-28, gradient_ai/alibaba-qwen3-32b, gradient_ai/anthropic-claude-3-opus, gradient_ai/anthropic-claude-3.5-haiku, gradient_ai/anthropic-claude-3.5-sonnet, gradient_ai/anthropic-claude-3.7-sonnet, gradient_ai/deepseek-r1-distill-llama-70b, gradient_ai/llama3-8b-instruct, gradient_ai/llama3.3-70b-instruct, gradient_ai/mistral-nemo-instruct-2407, gradient_ai/openai-gpt-4o, gradient_ai/openai-gpt-4o-mini, gradient_ai/openai-o3, gradient_ai/openai-o3-mini, lemonade/Qwen3-Coder-30B-A3B-Instruct-GGUF, lemonade/gpt-oss-20b-mxfp4-GGUF, lemonade/gpt-oss-120b-mxfp-GGUF, lemonade/Gemma-3-4b-it-GGUF, lemonade/Qwen3-4B-Instruct-2507-GGUF, groq/deepseek-r1-distill-llama-70b, groq/distil-whisper-large-v3-en, groq/gemma-7b-it, groq/gemma2-9b-it, groq/llama-3.1-405b-reasoning, groq/llama-3.1-70b-versatile, groq/llama-3.1-8b-instant, groq/llama-3.2-11b-text-preview, groq/llama-3.2-11b-vision-preview, groq/llama-3.2-1b-preview, groq/llama-3.2-3b-preview, groq/llama-3.2-90b-text-preview, groq/llama-3.2-90b-vision-preview, groq/llama-3.3-70b-specdec, groq/llama-3.3-70b-versatile, groq/llama-guard-3-8b, groq/llama2-70b-4096, groq/llama3-groq-70b-8192-tool-use-preview, groq/llama3-groq-8b-8192-tool-use-preview, groq/meta-llama/llama-4-maverick-17b-128e-instruct, groq/meta-llama/llama-4-scout-17b-16e-instruct, groq/mistral-saba-24b, groq/mixtral-8x7b-32768, groq/moonshotai/kimi-k2-instruct, groq/moonshotai/kimi-k2-instruct-0905, groq/openai/gpt-oss-120b, groq/openai/gpt-oss-20b, groq/playai-tts, groq/qwen/qwen3-32b, groq/whisper-large-v3, groq/whisper-large-v3-turbo, hd/1024-x-1024/dall-e-3, hd/1024-x-1792/dall-e-3, hd/1792-x-1024/dall-e-3, heroku/claude-3-5-haiku, heroku/claude-3-5-sonnet-latest, heroku/claude-3-7-sonnet, heroku/claude-4-sonnet, high/1024-x-1024/gpt-image-1, high/1024-x-1536/gpt-image-1, high/1536-x-1024/gpt-image-1, hyperbolic/NousResearch/Hermes-3-Llama-3.1-70B, hyperbolic/Qwen/QwQ-32B, hyperbolic/Qwen/Qwen2.5-72B-Instruct, hyperbolic/Qwen/Qwen2.5-Coder-32B-Instruct, hyperbolic/Qwen/Qwen3-235B-A22B, hyperbolic/deepseek-ai/DeepSeek-R1, hyperbolic/deepseek-ai/DeepSeek-R1-0528, hyperbolic/deepseek-ai/DeepSeek-V3, hyperbolic/deepseek-ai/DeepSeek-V3-0324, hyperbolic/meta-llama/Llama-3.2-3B-Instruct, hyperbolic/meta-llama/Llama-3.3-70B-Instruct, hyperbolic/meta-llama/Meta-Llama-3-70B-Instruct, hyperbolic/meta-llama/Meta-Llama-3.1-405B-Instruct, hyperbolic/meta-llama/Meta-Llama-3.1-70B-Instruct, hyperbolic/meta-llama/Meta-Llama-3.1-8B-Instruct, hyperbolic/moonshotai/Kimi-K2-Instruct, j2-light, j2-mid, j2-ultra, jamba-1.5, jamba-1.5-large, jamba-1.5-large@001, jamba-1.5-mini, jamba-1.5-mini@001, jamba-large-1.6, jamba-large-1.7, jamba-mini-1.6, jamba-mini-1.7, jina-reranker-v2-base-multilingual, jp.anthropic.claude-sonnet-4-5-20250929-v1:0, jp.anthropic.claude-haiku-4-5-20251001-v1:0, lambda_ai/deepseek-llama3.3-70b, lambda_ai/deepseek-r1-0528, lambda_ai/deepseek-r1-671b, lambda_ai/deepseek-v3-0324, lambda_ai/hermes3-405b, lambda_ai/hermes3-70b, lambda_ai/hermes3-8b, lambda_ai/lfm-40b, lambda_ai/lfm-7b, lambda_ai/llama-4-maverick-17b-128e-instruct-fp8, lambda_ai/llama-4-scout-17b-16e-instruct, lambda_ai/llama3.1-405b-instruct-fp8, lambda_ai/llama3.1-70b-instruct-fp8, lambda_ai/llama3.1-8b-instruct, lambda_ai/llama3.1-nemotron-70b-instruct-fp8, lambda_ai/llama3.2-11b-vision-instruct, lambda_ai/llama3.2-3b-instruct, lambda_ai/llama3.3-70b-instruct-fp8, lambda_ai/qwen25-coder-32b-instruct, lambda_ai/qwen3-32b-fp8, low/1024-x-1024/gpt-image-1, low/1024-x-1536/gpt-image-1, low/1536-x-1024/gpt-image-1, luminous-base, luminous-base-control, luminous-extended, luminous-extended-control, luminous-supreme, luminous-supreme-control, max-x-max/50-steps/stability.stable-diffusion-xl-v0, max-x-max/max-steps/stability.stable-diffusion-xl-v0, medium/1024-x-1024/gpt-image-1, medium/1024-x-1536/gpt-image-1, medium/1536-x-1024/gpt-image-1, low/1024-x-1024/gpt-image-1-mini, low/1024-x-1536/gpt-image-1-mini, low/1536-x-1024/gpt-image-1-mini, medium/1024-x-1024/gpt-image-1-mini, medium/1024-x-1536/gpt-image-1-mini, medium/1536-x-1024/gpt-image-1-mini, medlm-large, medlm-medium, meta.llama2-13b-chat-v1, meta.llama2-70b-chat-v1, meta.llama3-1-405b-instruct-v1:0, meta.llama3-1-70b-instruct-v1:0, meta.llama3-1-8b-instruct-v1:0, meta.llama3-2-11b-instruct-v1:0, meta.llama3-2-1b-instruct-v1:0, meta.llama3-2-3b-instruct-v1:0, meta.llama3-2-90b-instruct-v1:0, meta.llama3-3-70b-instruct-v1:0, meta.llama3-70b-instruct-v1:0, meta.llama3-8b-instruct-v1:0, meta.llama4-maverick-17b-instruct-v1:0, meta.llama4-scout-17b-instruct-v1:0, meta_llama/Llama-3.3-70B-Instruct, meta_llama/Llama-3.3-8B-Instruct, meta_llama/Llama-4-Maverick-17B-128E-Instruct-FP8, meta_llama/Llama-4-Scout-17B-16E-Instruct-FP8, mistral.mistral-7b-instruct-v0:2, mistral.mistral-large-2402-v1:0, mistral.mistral-large-2407-v1:0, mistral.mistral-small-2402-v1:0, mistral.mixtral-8x7b-instruct-v0:1, mistral/codestral-2405, mistral/codestral-latest, mistral/codestral-mamba-latest, mistral/devstral-medium-2507, mistral/devstral-small-2505, mistral/devstral-small-2507, mistral/magistral-medium-2506, mistral/mistral-ocr-latest, mistral/mistral-ocr-2505-completion, mistral/magistral-medium-latest, mistral/magistral-small-2506, mistral/magistral-small-latest, mistral/mistral-embed, mistral/mistral-large-2402, mistral/mistral-large-2407, mistral/mistral-large-2411, mistral/mistral-large-latest, mistral/mistral-medium, mistral/mistral-medium-2312, mistral/mistral-medium-2505, mistral/mistral-medium-latest, mistral/mistral-small, mistral/mistral-small-latest, mistral/mistral-tiny, mistral/open-codestral-mamba, mistral/open-mistral-7b, mistral/open-mistral-nemo, mistral/open-mistral-nemo-2407, mistral/open-mixtral-8x22b, mistral/open-mixtral-8x7b, mistral/pixtral-12b-2409, mistral/pixtral-large-2411, mistral/pixtral-large-latest, moonshot/kimi-k2-0711-preview, moonshot/kimi-latest, moonshot/kimi-latest-128k, moonshot/kimi-latest-32k, moonshot/kimi-latest-8k, moonshot/kimi-thinking-preview, moonshot/moonshot-v1-128k, moonshot/moonshot-v1-128k-0430, moonshot/moonshot-v1-128k-vision-preview, moonshot/moonshot-v1-32k, moonshot/moonshot-v1-32k-0430, moonshot/moonshot-v1-32k-vision-preview, moonshot/moonshot-v1-8k, moonshot/moonshot-v1-8k-0430, moonshot/moonshot-v1-8k-vision-preview, moonshot/moonshot-v1-auto, morph/morph-v3-fast, morph/morph-v3-large, multimodalembedding, multimodalembedding@001, nscale/Qwen/QwQ-32B, nscale/Qwen/Qwen2.5-Coder-32B-Instruct, nscale/Qwen/Qwen2.5-Coder-3B-Instruct, nscale/Qwen/Qwen2.5-Coder-7B-Instruct, nscale/black-forest-labs/FLUX.1-schnell, nscale/deepseek-ai/DeepSeek-R1-Distill-Llama-70B, nscale/deepseek-ai/DeepSeek-R1-Distill-Llama-8B, nscale/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, nscale/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, nscale/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, nscale/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, nscale/meta-llama/Llama-3.1-8B-Instruct, nscale/meta-llama/Llama-3.3-70B-Instruct, nscale/meta-llama/Llama-4-Scout-17B-16E-Instruct, nscale/mistralai/mixtral-8x22b-instruct-v0.1, nscale/stabilityai/stable-diffusion-xl-base-1.0, o1, o1-2024-12-17, o1-mini, o1-mini-2024-09-12, o1-preview, o1-preview-2024-09-12, o1-pro, o1-pro-2025-03-19, o3, o3-2025-04-16, o3-deep-research, o3-deep-research-2025-06-26, o3-mini, o3-mini-2025-01-31, o3-pro, o3-pro-2025-06-10, o4-mini, o4-mini-2025-04-16, o4-mini-deep-research, o4-mini-deep-research-2025-06-26, oci/meta.llama-3.1-405b-instruct, oci/meta.llama-3.2-90b-vision-instruct, oci/meta.llama-3.3-70b-instruct, oci/meta.llama-4-maverick-17b-128e-instruct-fp8, oci/meta.llama-4-scout-17b-16e-instruct, oci/xai.grok-3, oci/xai.grok-3-fast, oci/xai.grok-3-mini, oci/xai.grok-3-mini-fast, oci/xai.grok-4, oci/cohere.command-latest, oci/cohere.command-a-03-2025, oci/cohere.command-plus-latest, ollama/codegeex4, ollama/codegemma, ollama/codellama, ollama/deepseek-coder-v2-base, ollama/deepseek-coder-v2-instruct, ollama/deepseek-coder-v2-lite-base, ollama/deepseek-coder-v2-lite-instruct, ollama/deepseek-v3.1:671b-cloud, ollama/gpt-oss:120b-cloud, ollama/gpt-oss:20b-cloud, ollama/internlm2_5-20b-chat, ollama/llama2, ollama/llama2-uncensored, ollama/llama2:13b, ollama/llama2:70b, ollama/llama2:7b, ollama/llama3, ollama/llama3.1, ollama/llama3:70b, ollama/llama3:8b, ollama/mistral, ollama/mistral-7B-Instruct-v0.1, ollama/mistral-7B-Instruct-v0.2, ollama/mistral-large-instruct-2407, ollama/mixtral-8x22B-Instruct-v0.1, ollama/mixtral-8x7B-Instruct-v0.1, ollama/orca-mini, ollama/qwen3-coder:480b-cloud, ollama/vicuna, omni-moderation-2024-09-26, omni-moderation-latest, omni-moderation-latest-intents, openai.gpt-oss-120b-1:0, openai.gpt-oss-20b-1:0, openrouter/anthropic/claude-2, openrouter/anthropic/claude-3-5-haiku, openrouter/anthropic/claude-3-5-haiku-20241022, openrouter/anthropic/claude-3-haiku, openrouter/anthropic/claude-3-haiku-20240307, openrouter/anthropic/claude-3-opus, openrouter/anthropic/claude-3-sonnet, openrouter/anthropic/claude-3.5-sonnet, openrouter/anthropic/claude-3.5-sonnet:beta, openrouter/anthropic/claude-3.7-sonnet, openrouter/anthropic/claude-3.7-sonnet:beta, openrouter/anthropic/claude-instant-v1, openrouter/anthropic/claude-opus-4, openrouter/anthropic/claude-opus-4.1, openrouter/anthropic/claude-sonnet-4, openrouter/anthropic/claude-sonnet-4.5, openrouter/bytedance/ui-tars-1.5-7b, openrouter/cognitivecomputations/dolphin-mixtral-8x7b, openrouter/cohere/command-r-plus, openrouter/databricks/dbrx-instruct, openrouter/deepseek/deepseek-chat, openrouter/deepseek/deepseek-chat-v3-0324, openrouter/deepseek/deepseek-chat-v3.1, openrouter/deepseek/deepseek-coder, openrouter/deepseek/deepseek-r1, openrouter/deepseek/deepseek-r1-0528, openrouter/fireworks/firellava-13b, openrouter/google/gemini-2.0-flash-001, openrouter/google/gemini-2.5-flash, openrouter/google/gemini-2.5-pro, openrouter/google/gemini-pro-1.5, openrouter/google/gemini-pro-vision, openrouter/google/palm-2-chat-bison, openrouter/google/palm-2-codechat-bison, openrouter/gryphe/mythomax-l2-13b, openrouter/jondurbin/airoboros-l2-70b-2.1, openrouter/mancer/weaver, openrouter/meta-llama/codellama-34b-instruct, openrouter/meta-llama/llama-2-13b-chat, openrouter/meta-llama/llama-2-70b-chat, openrouter/meta-llama/llama-3-70b-instruct, openrouter/meta-llama/llama-3-70b-instruct:nitro, openrouter/meta-llama/llama-3-8b-instruct:extended, openrouter/meta-llama/llama-3-8b-instruct:free, openrouter/microsoft/wizardlm-2-8x22b:nitro, openrouter/mistralai/mistral-7b-instruct, openrouter/mistralai/mistral-7b-instruct:free, openrouter/mistralai/mistral-large, openrouter/mistralai/mistral-small-3.1-24b-instruct, openrouter/mistralai/mistral-small-3.2-24b-instruct, openrouter/mistralai/mixtral-8x22b-instruct, openrouter/nousresearch/nous-hermes-llama2-13b, openrouter/openai/gpt-3.5-turbo, openrouter/openai/gpt-3.5-turbo-16k, openrouter/openai/gpt-4, openrouter/openai/gpt-4-vision-preview, openrouter/openai/gpt-4.1, openrouter/openai/gpt-4.1-2025-04-14, openrouter/openai/gpt-4.1-mini, openrouter/openai/gpt-4.1-mini-2025-04-14, openrouter/openai/gpt-4.1-nano, openrouter/openai/gpt-4.1-nano-2025-04-14, openrouter/openai/gpt-4o, openrouter/openai/gpt-4o-2024-05-13, openrouter/openai/gpt-5-chat, openrouter/openai/gpt-5-codex, openrouter/openai/gpt-5, openrouter/openai/gpt-5-mini, openrouter/openai/gpt-5-nano, openrouter/openai/gpt-oss-120b, openrouter/openai/gpt-oss-20b, openrouter/openai/o1, openrouter/openai/o1-mini, openrouter/openai/o1-mini-2024-09-12, openrouter/openai/o1-preview, openrouter/openai/o1-preview-2024-09-12, openrouter/openai/o3-mini, openrouter/openai/o3-mini-high, openrouter/pygmalionai/mythalion-13b, openrouter/qwen/qwen-2.5-coder-32b-instruct, openrouter/qwen/qwen-vl-plus, openrouter/qwen/qwen3-coder, openrouter/switchpoint/router, openrouter/undi95/remm-slerp-l2-13b, openrouter/x-ai/grok-4, openrouter/x-ai/grok-4-fast:free, ovhcloud/DeepSeek-R1-Distill-Llama-70B, ovhcloud/Llama-3.1-8B-Instruct, ovhcloud/Meta-Llama-3_1-70B-Instruct, ovhcloud/Meta-Llama-3_3-70B-Instruct, ovhcloud/Mistral-7B-Instruct-v0.3, ovhcloud/Mistral-Nemo-Instruct-2407, ovhcloud/Mistral-Small-3.2-24B-Instruct-2506, ovhcloud/Mixtral-8x7B-Instruct-v0.1, ovhcloud/Qwen2.5-Coder-32B-Instruct, ovhcloud/Qwen2.5-VL-72B-Instruct, ovhcloud/Qwen3-32B, ovhcloud/gpt-oss-120b, ovhcloud/gpt-oss-20b, ovhcloud/llava-v1.6-mistral-7b-hf, ovhcloud/mamba-codestral-7B-v0.1, palm/chat-bison, palm/chat-bison-001, palm/text-bison, palm/text-bison-001, palm/text-bison-safety-off, palm/text-bison-safety-recitation-off, perplexity/codellama-34b-instruct, perplexity/codellama-70b-instruct, perplexity/llama-2-70b-chat, perplexity/llama-3.1-70b-instruct, perplexity/llama-3.1-8b-instruct, perplexity/llama-3.1-sonar-huge-128k-online, perplexity/llama-3.1-sonar-large-128k-chat, perplexity/llama-3.1-sonar-large-128k-online, perplexity/llama-3.1-sonar-small-128k-chat, perplexity/llama-3.1-sonar-small-128k-online, perplexity/mistral-7b-instruct, perplexity/mixtral-8x7b-instruct, perplexity/pplx-70b-chat, perplexity/pplx-70b-online, perplexity/pplx-7b-chat, perplexity/pplx-7b-online, perplexity/sonar, perplexity/sonar-deep-research, perplexity/sonar-medium-chat, perplexity/sonar-medium-online, perplexity/sonar-pro, perplexity/sonar-reasoning, perplexity/sonar-reasoning-pro, perplexity/sonar-small-chat, perplexity/sonar-small-online, qwen.qwen3-coder-480b-a35b-v1:0, qwen.qwen3-235b-a22b-2507-v1:0, qwen.qwen3-coder-30b-a3b-v1:0, qwen.qwen3-32b-v1:0, recraft/recraftv2, recraft/recraftv3, replicate/meta/llama-2-13b, replicate/meta/llama-2-13b-chat, replicate/meta/llama-2-70b, replicate/meta/llama-2-70b-chat, replicate/meta/llama-2-7b, replicate/meta/llama-2-7b-chat, replicate/meta/llama-3-70b, replicate/meta/llama-3-70b-instruct, replicate/meta/llama-3-8b, replicate/meta/llama-3-8b-instruct, replicate/mistralai/mistral-7b-instruct-v0.2, replicate/mistralai/mistral-7b-v0.1, replicate/mistralai/mixtral-8x7b-instruct-v0.1, rerank-english-v2.0, rerank-english-v3.0, rerank-multilingual-v2.0, rerank-multilingual-v3.0, rerank-v3.5, nvidia_nim/nvidia/nv-rerankqa-mistral-4b-v3, nvidia_nim/nvidia/llama-3_2-nv-rerankqa-1b-v2, sagemaker/meta-textgeneration-llama-2-13b, sagemaker/meta-textgeneration-llama-2-13b-f, sagemaker/meta-textgeneration-llama-2-70b, sagemaker/meta-textgeneration-llama-2-70b-b-f, sagemaker/meta-textgeneration-llama-2-7b, sagemaker/meta-textgeneration-llama-2-7b-f, sambanova/DeepSeek-R1, sambanova/DeepSeek-R1-Distill-Llama-70B, sambanova/DeepSeek-V3-0324, sambanova/Llama-4-Maverick-17B-128E-Instruct, sambanova/Llama-4-Scout-17B-16E-Instruct, sambanova/Meta-Llama-3.1-405B-Instruct, sambanova/Meta-Llama-3.1-8B-Instruct, sambanova/Meta-Llama-3.2-1B-Instruct, sambanova/Meta-Llama-3.2-3B-Instruct, sambanova/Meta-Llama-3.3-70B-Instruct, sambanova/Meta-Llama-Guard-3-8B, sambanova/QwQ-32B, sambanova/Qwen2-Audio-7B-Instruct, sambanova/Qwen3-32B, sambanova/DeepSeek-V3.1, sambanova/gpt-oss-120b, snowflake/claude-3-5-sonnet, snowflake/deepseek-r1, snowflake/gemma-7b, snowflake/jamba-1.5-large, snowflake/jamba-1.5-mini, snowflake/jamba-instruct, snowflake/llama2-70b-chat, snowflake/llama3-70b, snowflake/llama3-8b, snowflake/llama3.1-405b, snowflake/llama3.1-70b, snowflake/llama3.1-8b, snowflake/llama3.2-1b, snowflake/llama3.2-3b, snowflake/llama3.3-70b, snowflake/mistral-7b, snowflake/mistral-large, snowflake/mistral-large2, snowflake/mixtral-8x7b, snowflake/reka-core, snowflake/reka-flash, snowflake/snowflake-arctic, snowflake/snowflake-llama-3.1-405b, snowflake/snowflake-llama-3.3-70b, stability.sd3-5-large-v1:0, stability.sd3-large-v1:0, stability.stable-image-core-v1:0, stability.stable-image-core-v1:1, stability.stable-image-ultra-v1:0, stability.stable-image-ultra-v1:1, standard/1024-x-1024/dall-e-3, standard/1024-x-1792/dall-e-3, standard/1792-x-1024/dall-e-3, text-bison, text-bison32k, text-bison32k@002, text-bison@001, text-bison@002, text-completion-codestral/codestral-2405, text-completion-codestral/codestral-latest, text-embedding-004, text-embedding-005, text-embedding-3-large, text-embedding-3-small, text-embedding-ada-002, text-embedding-ada-002-v2, text-embedding-large-exp-03-07, text-embedding-preview-0409, text-moderation-007, text-moderation-latest, text-moderation-stable, text-multilingual-embedding-002, text-multilingual-embedding-preview-0409, text-unicorn, text-unicorn@001, textembedding-gecko, textembedding-gecko-multilingual, textembedding-gecko-multilingual@001, textembedding-gecko@001, textembedding-gecko@003, together-ai-21.1b-41b, together-ai-4.1b-8b, together-ai-41.1b-80b, together-ai-8.1b-21b, together-ai-81.1b-110b, together-ai-embedding-151m-to-350m, together-ai-embedding-up-to-150m, together_ai/baai/bge-base-en-v1.5, together_ai/BAAI/bge-base-en-v1.5, together-ai-up-to-4b, together_ai/Qwen/Qwen2.5-72B-Instruct-Turbo, together_ai/Qwen/Qwen2.5-7B-Instruct-Turbo, together_ai/Qwen/Qwen3-235B-A22B-Instruct-2507-tput, together_ai/Qwen/Qwen3-235B-A22B-Thinking-2507, together_ai/Qwen/Qwen3-235B-A22B-fp8-tput, together_ai/Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8, together_ai/deepseek-ai/DeepSeek-R1, together_ai/deepseek-ai/DeepSeek-R1-0528-tput, together_ai/deepseek-ai/DeepSeek-V3, together_ai/deepseek-ai/DeepSeek-V3.1, together_ai/meta-llama/Llama-3.2-3B-Instruct-Turbo, together_ai/meta-llama/Llama-3.3-70B-Instruct-Turbo, together_ai/meta-llama/Llama-3.3-70B-Instruct-Turbo-Free, together_ai/meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8, together_ai/meta-llama/Llama-4-Scout-17B-16E-Instruct, together_ai/meta-llama/Meta-Llama-3.1-405B-Instruct-Turbo, together_ai/meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo, together_ai/meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo, together_ai/mistralai/Mistral-7B-Instruct-v0.1, together_ai/mistralai/Mistral-Small-24B-Instruct-2501, together_ai/mistralai/Mixtral-8x7B-Instruct-v0.1, together_ai/moonshotai/Kimi-K2-Instruct, together_ai/openai/gpt-oss-120b, together_ai/openai/gpt-oss-20b, together_ai/togethercomputer/CodeLlama-34b-Instruct, together_ai/zai-org/GLM-4.5-Air-FP8, together_ai/moonshotai/Kimi-K2-Instruct-0905, together_ai/Qwen/Qwen3-Next-80B-A3B-Instruct, together_ai/Qwen/Qwen3-Next-80B-A3B-Thinking, tts-1, tts-1-hd, us.amazon.nova-lite-v1:0, us.amazon.nova-micro-v1:0, us.amazon.nova-premier-v1:0, us.amazon.nova-pro-v1:0, us.anthropic.claude-3-5-haiku-20241022-v1:0, us.anthropic.claude-haiku-4-5-20251001-v1:0, us.anthropic.claude-3-5-sonnet-20240620-v1:0, us.anthropic.claude-3-5-sonnet-20241022-v2:0, us.anthropic.claude-3-7-sonnet-20250219-v1:0, us.anthropic.claude-3-haiku-20240307-v1:0, us.anthropic.claude-3-opus-20240229-v1:0, us.anthropic.claude-3-sonnet-20240229-v1:0, us.anthropic.claude-opus-4-1-20250805-v1:0, us.anthropic.claude-sonnet-4-5-20250929-v1:0, au.anthropic.claude-haiku-4-5-20251001-v1:0, us.anthropic.claude-opus-4-20250514-v1:0, us.anthropic.claude-sonnet-4-20250514-v1:0, us.deepseek.r1-v1:0, us.meta.llama3-1-405b-instruct-v1:0, us.meta.llama3-1-70b-instruct-v1:0, us.meta.llama3-1-8b-instruct-v1:0, us.meta.llama3-2-11b-instruct-v1:0, us.meta.llama3-2-1b-instruct-v1:0, us.meta.llama3-2-3b-instruct-v1:0, us.meta.llama3-2-90b-instruct-v1:0, us.meta.llama3-3-70b-instruct-v1:0, us.meta.llama4-maverick-17b-instruct-v1:0, us.meta.llama4-scout-17b-instruct-v1:0, us.mistral.pixtral-large-2502-v1:0, v0/v0-1.0-md, v0/v0-1.5-lg, v0/v0-1.5-md, vercel_ai_gateway/alibaba/qwen-3-14b, vercel_ai_gateway/glm-4.6, vercel_ai_gateway/alibaba/qwen-3-235b, vercel_ai_gateway/alibaba/qwen-3-30b, vercel_ai_gateway/alibaba/qwen-3-32b, vercel_ai_gateway/alibaba/qwen3-coder, vercel_ai_gateway/amazon/nova-lite, vercel_ai_gateway/amazon/nova-micro, vercel_ai_gateway/amazon/nova-pro, vercel_ai_gateway/amazon/titan-embed-text-v2, vercel_ai_gateway/anthropic/claude-3-haiku, vercel_ai_gateway/anthropic/claude-3-opus, vercel_ai_gateway/anthropic/claude-3.5-haiku, vercel_ai_gateway/anthropic/claude-3.5-sonnet, vercel_ai_gateway/anthropic/claude-3.7-sonnet, vercel_ai_gateway/anthropic/claude-4-opus, vercel_ai_gateway/anthropic/claude-4-sonnet, vercel_ai_gateway/cohere/command-a, vercel_ai_gateway/cohere/command-r, vercel_ai_gateway/cohere/command-r-plus, vercel_ai_gateway/cohere/embed-v4.0, vercel_ai_gateway/deepseek/deepseek-r1, vercel_ai_gateway/deepseek/deepseek-r1-distill-llama-70b, vercel_ai_gateway/deepseek/deepseek-v3, vercel_ai_gateway/google/gemini-2.0-flash, vercel_ai_gateway/google/gemini-2.0-flash-lite, vercel_ai_gateway/google/gemini-2.5-flash, vercel_ai_gateway/google/gemini-2.5-pro, vercel_ai_gateway/google/gemini-embedding-001, vercel_ai_gateway/google/gemma-2-9b, vercel_ai_gateway/google/text-embedding-005, vercel_ai_gateway/google/text-multilingual-embedding-002, vercel_ai_gateway/inception/mercury-coder-small, vercel_ai_gateway/meta/llama-3-70b, vercel_ai_gateway/meta/llama-3-8b, vercel_ai_gateway/meta/llama-3.1-70b, vercel_ai_gateway/meta/llama-3.1-8b, vercel_ai_gateway/meta/llama-3.2-11b, vercel_ai_gateway/meta/llama-3.2-1b, vercel_ai_gateway/meta/llama-3.2-3b, vercel_ai_gateway/meta/llama-3.2-90b, vercel_ai_gateway/meta/llama-3.3-70b, vercel_ai_gateway/meta/llama-4-maverick, vercel_ai_gateway/meta/llama-4-scout, vercel_ai_gateway/mistral/codestral, vercel_ai_gateway/mistral/codestral-embed, vercel_ai_gateway/mistral/devstral-small, vercel_ai_gateway/mistral/magistral-medium, vercel_ai_gateway/mistral/magistral-small, vercel_ai_gateway/mistral/ministral-3b, vercel_ai_gateway/mistral/ministral-8b, vercel_ai_gateway/mistral/mistral-embed, vercel_ai_gateway/mistral/mistral-large, vercel_ai_gateway/mistral/mistral-saba-24b, vercel_ai_gateway/mistral/mistral-small, vercel_ai_gateway/mistral/mixtral-8x22b-instruct, vercel_ai_gateway/mistral/pixtral-12b, vercel_ai_gateway/mistral/pixtral-large, vercel_ai_gateway/moonshotai/kimi-k2, vercel_ai_gateway/morph/morph-v3-fast, vercel_ai_gateway/morph/morph-v3-large, vercel_ai_gateway/openai/gpt-3.5-turbo, vercel_ai_gateway/openai/gpt-3.5-turbo-instruct, vercel_ai_gateway/openai/gpt-4-turbo, vercel_ai_gateway/openai/gpt-4.1, vercel_ai_gateway/openai/gpt-4.1-mini, vercel_ai_gateway/openai/gpt-4.1-nano, vercel_ai_gateway/openai/gpt-4o, vercel_ai_gateway/openai/gpt-4o-mini, vercel_ai_gateway/openai/o1, vercel_ai_gateway/openai/o3, vercel_ai_gateway/openai/o3-mini, vercel_ai_gateway/openai/o4-mini, vercel_ai_gateway/openai/text-embedding-3-large, vercel_ai_gateway/openai/text-embedding-3-small, vercel_ai_gateway/openai/text-embedding-ada-002, vercel_ai_gateway/perplexity/sonar, vercel_ai_gateway/perplexity/sonar-pro, vercel_ai_gateway/perplexity/sonar-reasoning, vercel_ai_gateway/perplexity/sonar-reasoning-pro, vercel_ai_gateway/vercel/v0-1.0-md, vercel_ai_gateway/vercel/v0-1.5-md, vercel_ai_gateway/xai/grok-2, vercel_ai_gateway/xai/grok-2-vision, vercel_ai_gateway/xai/grok-3, vercel_ai_gateway/xai/grok-3-fast, vercel_ai_gateway/xai/grok-3-mini, vercel_ai_gateway/xai/grok-3-mini-fast, vercel_ai_gateway/xai/grok-4, vercel_ai_gateway/zai/glm-4.5, vercel_ai_gateway/zai/glm-4.5-air, vertex_ai/claude-3-5-haiku, vertex_ai/claude-3-5-haiku@20241022, vertex_ai/claude-haiku-4-5@20251001, vertex_ai/claude-3-5-sonnet, vertex_ai/claude-3-5-sonnet-v2, vertex_ai/claude-3-5-sonnet-v2@20241022, vertex_ai/claude-3-5-sonnet@20240620, vertex_ai/claude-3-7-sonnet@20250219, vertex_ai/claude-3-haiku, vertex_ai/claude-3-haiku@20240307, vertex_ai/claude-3-opus, vertex_ai/claude-3-opus@20240229, vertex_ai/claude-3-sonnet, vertex_ai/claude-3-sonnet@20240229, vertex_ai/claude-opus-4, vertex_ai/claude-opus-4-1, vertex_ai/claude-opus-4-1@20250805, vertex_ai/claude-sonnet-4-5, vertex_ai/claude-sonnet-4-5@20250929, vertex_ai/claude-opus-4@20250514, vertex_ai/claude-sonnet-4, vertex_ai/claude-sonnet-4@20250514, vertex_ai/codestral-2501, vertex_ai/codestral@2405, vertex_ai/codestral@latest, vertex_ai/deepseek-ai/deepseek-v3.1-maas, vertex_ai/deepseek-ai/deepseek-r1-0528-maas, vertex_ai/imagegeneration@006, vertex_ai/imagen-3.0-fast-generate-001, vertex_ai/imagen-3.0-generate-001, vertex_ai/imagen-3.0-generate-002, vertex_ai/imagen-4.0-fast-generate-001, vertex_ai/imagen-4.0-generate-001, vertex_ai/imagen-4.0-ultra-generate-001, vertex_ai/jamba-1.5, vertex_ai/jamba-1.5-large, vertex_ai/jamba-1.5-large@001, vertex_ai/jamba-1.5-mini, vertex_ai/jamba-1.5-mini@001, vertex_ai/meta/llama-3.1-405b-instruct-maas, vertex_ai/meta/llama-3.1-70b-instruct-maas, vertex_ai/meta/llama-3.1-8b-instruct-maas, vertex_ai/meta/llama-3.2-90b-vision-instruct-maas, vertex_ai/meta/llama-4-maverick-17b-128e-instruct-maas, vertex_ai/meta/llama-4-maverick-17b-16e-instruct-maas, vertex_ai/meta/llama-4-scout-17b-128e-instruct-maas, vertex_ai/meta/llama-4-scout-17b-16e-instruct-maas, vertex_ai/meta/llama3-405b-instruct-maas, vertex_ai/meta/llama3-70b-instruct-maas, vertex_ai/meta/llama3-8b-instruct-maas, vertex_ai/mistral-large-2411, vertex_ai/mistral-large@2407, vertex_ai/mistral-large@2411-001, vertex_ai/mistral-large@latest, vertex_ai/mistral-nemo@2407, vertex_ai/mistral-nemo@latest, vertex_ai/mistral-small-2503, vertex_ai/mistral-small-2503@001, vertex_ai/openai/gpt-oss-120b-maas, vertex_ai/openai/gpt-oss-20b-maas, vertex_ai/qwen/qwen3-235b-a22b-instruct-2507-maas, vertex_ai/qwen/qwen3-coder-480b-a35b-instruct-maas, vertex_ai/qwen/qwen3-next-80b-a3b-instruct-maas, vertex_ai/qwen/qwen3-next-80b-a3b-thinking-maas, vertex_ai/veo-2.0-generate-001, vertex_ai/veo-3.0-fast-generate-preview, vertex_ai/veo-3.0-generate-preview, voyage/rerank-2, voyage/rerank-2-lite, voyage/voyage-2, voyage/voyage-3, voyage/voyage-3-large, voyage/voyage-3-lite, voyage/voyage-code-2, voyage/voyage-code-3, voyage/voyage-context-3, voyage/voyage-finance-2, voyage/voyage-large-2, voyage/voyage-law-2, voyage/voyage-lite-01, voyage/voyage-lite-02-instruct, voyage/voyage-multimodal-3, wandb/openai/gpt-oss-120b, wandb/openai/gpt-oss-20b, wandb/zai-org/GLM-4.5, wandb/Qwen/Qwen3-235B-A22B-Instruct-2507, wandb/Qwen/Qwen3-Coder-480B-A35B-Instruct, wandb/Qwen/Qwen3-235B-A22B-Thinking-2507, wandb/moonshotai/Kimi-K2-Instruct, wandb/meta-llama/Llama-3.1-8B-Instruct, wandb/deepseek-ai/DeepSeek-V3.1, wandb/deepseek-ai/DeepSeek-R1-0528, wandb/deepseek-ai/DeepSeek-V3-0324, wandb/meta-llama/Llama-3.3-70B-Instruct, wandb/meta-llama/Llama-4-Scout-17B-16E-Instruct, wandb/microsoft/Phi-4-mini-instruct, watsonx/ibm/granite-3-8b-instruct, watsonx/mistralai/mistral-large, watsonx/bigscience/mt0-xxl-13b, watsonx/core42/jais-13b-chat, watsonx/google/flan-t5-xl-3b, watsonx/ibm/granite-13b-chat-v2, watsonx/ibm/granite-13b-instruct-v2, watsonx/ibm/granite-3-3-8b-instruct, watsonx/ibm/granite-4-h-small, watsonx/ibm/granite-guardian-3-2-2b, watsonx/ibm/granite-guardian-3-3-8b, watsonx/ibm/granite-ttm-1024-96-r2, watsonx/ibm/granite-ttm-1536-96-r2, watsonx/ibm/granite-ttm-512-96-r2, watsonx/ibm/granite-vision-3-2-2b, watsonx/meta-llama/llama-3-2-11b-vision-instruct, watsonx/meta-llama/llama-3-2-1b-instruct, watsonx/meta-llama/llama-3-2-3b-instruct, watsonx/meta-llama/llama-3-2-90b-vision-instruct, watsonx/meta-llama/llama-3-3-70b-instruct, watsonx/meta-llama/llama-4-maverick-17b, watsonx/meta-llama/llama-guard-3-11b-vision, watsonx/mistralai/mistral-medium-2505, watsonx/mistralai/mistral-small-2503, watsonx/mistralai/mistral-small-3-1-24b-instruct-2503, watsonx/mistralai/pixtral-12b-2409, watsonx/openai/gpt-oss-120b, watsonx/sdaia/allam-1-13b-instruct, whisper-1, xai/grok-2, xai/grok-2-1212, xai/grok-2-latest, xai/grok-2-vision, xai/grok-2-vision-1212, xai/grok-2-vision-latest, xai/grok-3, xai/grok-3-beta, xai/grok-3-fast-beta, xai/grok-3-fast-latest, xai/grok-3-latest, xai/grok-3-mini, xai/grok-3-mini-beta, xai/grok-3-mini-fast, xai/grok-3-mini-fast-beta, xai/grok-3-mini-fast-latest, xai/grok-3-mini-latest, xai/grok-4, xai/grok-4-fast-reasoning, xai/grok-4-fast-non-reasoning, xai/grok-4-0709, xai/grok-4-latest, xai/grok-beta, xai/grok-code-fast, xai/grok-code-fast-1, xai/grok-code-fast-1-0825, xai/grok-vision-beta], `user_message` (str)
**Outputs:** `assistant_response` (Message), `tool_output` (Message), `output_thread_id` (Message), `output_assistant_id` (Message), `output_vs_id` (Message)

#### Astra DB Chat Memory
**Description:** Retrieves and store chat messages from Astra DB.
**Inputs:** `api_endpoint` (str), `collection_name` (str), `namespace` (str), `session_id` (str), `token` (str)
**Outputs:** `memory` (Message)

#### Astra Vectorize
**Description:** Configuration options for Astra Vectorize server-side embeddings. 
**Inputs:** `api_key_name` (str), `authentication` (dict), `model_name` (str), `model_parameters` (dict), `provider` (str) [options: Azure OpenAI, Hugging Face - Dedicated, Hugging Face - Serverless, Jina AI, Mistral AI, NVIDIA, OpenAI, Upstage, Voyage AI], `provider_api_key` (str)
**Outputs:** `config` (Message)

#### Astra DB CQL
**Description:** Create a tool to get transactional data from DataStax Astra DB CQL Table
**Inputs:** `api_endpoint` (str), `clustering_keys` (dict), `keyspace` (str), `number_of_results` (int), `partition_keys` (dict), `projection_fields` (str), `static_filters` (dict), `table_name` (str), `token` (str), `tool_description` (str), `tool_name` (str), `tools_params` (table)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Astra DB Graph
**Description:** Implementation of Graph Vector Store using Astra DB
**Inputs:** `embedding_model` (other), `ingest_data` (other), `api_endpoint` (str), `batch_size` (int), `bulk_delete_concurrency` (int), `bulk_insert_batch_concurrency` (int), `bulk_insert_overwrite_concurrency` (int), `collection_indexing_policy` (str), `collection_name` (str), `keyspace` (str), `metadata_incoming_links_key` (str), `metadata_indexing_exclude` (str), `metadata_indexing_include` (str), `metric` (str) [options: cosine, dot_product, euclidean], `number_of_results` (int), `pre_delete_collection` (bool), `search_filter` (dict), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: Similarity, Similarity with score threshold, MMR (Max Marginal Relevance), Graph Traversal, MMR (Max Marginal Relevance) Graph Traversal], `setup_mode` (str) [options: Sync, Off], `should_cache_vector_store` (bool), `token` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### Astra DB Tool
**Description:** Tool to run hybrid vector and metadata search on DataStax Astra DB Collection
**Inputs:** `embedding` (other), `api_endpoint` (str), `collection_name` (str), `keyspace` (str), `number_of_results` (int), `projection_attributes` (str), `semantic_search_instruction` (str), `static_filters` (dict), `token` (str), `tool_description` (str), `tool_name` (str), `tool_params` (dict), `tools_params_v2` (table), `use_search_query` (bool), `use_vectorize` (bool)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Astra DB
**Description:** Ingest and search documents in Astra DB
**Inputs:** `embedding_model` (other), `ingest_data` (other), `advanced_search_filter` (NestedDict), `api_endpoint` (str), `astradb_vectorstore_kwargs` (NestedDict), `autodetect_collection` (bool), `collection_name` (str), `content_field` (str), `database_name` (str), `deletion_field` (str), `environment` (str) [options: prod, test, dev], `ignore_invalid_documents` (bool), `keyspace` (str), `lexical_terms` (query), `number_of_results` (int), `reranker` (str), `search_method` (str) [options: Hybrid Search, Vector Search], `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: Similarity, Similarity with score threshold, MMR (Max Marginal Relevance)], `should_cache_vector_store` (bool), `token` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message), `vectorstoreconnection` (Message)

#### Create Assistant
**Description:** Creates an Assistant and returns it's id
**Inputs:** `assistant_name` (str), `env_set` (str), `instructions` (str), `model` (str)
**Outputs:** `assistant_id` (Message)

#### Create Assistant Thread
**Description:** Creates a thread and returns the thread id
**Inputs:** `env_set` (str)
**Outputs:** `thread_id` (Message)

#### Dotenv
**Description:** Load .env file into env vars
**Inputs:** `dotenv_file_content` (str)
**Outputs:** `env_set` (Message)

#### Get Assistant name
**Description:** Assistant by id
**Inputs:** `assistant_id` (str), `env_set` (str)
**Outputs:** `assistant_name` (Message)

#### Get Environment Variable
**Description:** Gets the value of an environment variable from the system.
**Inputs:** `env_var_name` (str)
**Outputs:** `env_var_value` (Message)

#### Graph RAG
**Description:** Graph RAG traversal for vector store.
**Inputs:** `embedding_model` (other), `vector_store` (other), `edge_definition` (str), `graphrag_strategy_kwargs` (NestedDict), `search_query` (str), `strategy` (str) [options: Eager, Mmr, NodeTracker, Scored]
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### Hyper-Converged Database
**Description:** Implementation of Vector Store using Hyper-Converged Database (HCD) with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `api_endpoint` (str), `batch_size` (int), `bulk_delete_concurrency` (int), `bulk_insert_batch_concurrency` (int), `bulk_insert_overwrite_concurrency` (int), `ca_certificate` (str), `collection_indexing_policy` (str), `collection_name` (str), `metadata_indexing_exclude` (str), `metadata_indexing_include` (str), `metric` (str) [options: cosine, dot_product, euclidean], `namespace` (str), `number_of_results` (int), `password` (str), `pre_delete_collection` (bool), `search_filter` (dict), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: Similarity, Similarity with score threshold, MMR (Max Marginal Relevance)], `setup_mode` (str) [options: Sync, Async, Off], `should_cache_vector_store` (bool), `username` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### List Assistants
**Description:** Returns a list of assistant id's
**Outputs:** `assistants` (Message)

#### Run Assistant
**Description:** Executes an Assistant Run against a thread
**Inputs:** `assistant_id` (str), `env_set` (str), `thread_id` (str), `user_message` (str)
**Outputs:** `assistant_response` (Message)

### DEEPSEEK (1 components)

#### DeepSeek
**Description:** Generate text using DeepSeek LLMs.
**Inputs:** `api_base` (str), `api_key` (str), `input_value` (str), `json_mode` (bool), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str) [options: deepseek-chat], `seed` (int), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### DOCLING (4 components)

#### Chunk DoclingDocument
**Description:** Use the DocumentDocument chunkers to split the document into chunks.
**Inputs:** `data_inputs` (other), `chunker` (str) [options: HybridChunker, HierarchicalChunker], `doc_key` (str), `hf_model_name` (str), `max_tokens` (int), `openai_model_name` (str), `provider` (str) [options: Hugging Face, OpenAI]
**Outputs:** `dataframe` (Message)

#### Docling
**Description:** Uses Docling to process input documents running the Docling models locally.
**Inputs:** `file_path` (other), `path` (file), `delete_server_file_after_processing` (bool), `ignore_unspecified_files` (bool), `ignore_unsupported_extensions` (bool), `ocr_engine` (str) [options: None, easyocr, tesserocr, rapidocr, ocrmac], `pipeline` (str) [options: standard, vlm], `separator` (str), `silent_errors` (bool)
**Outputs:** `dataframe` (Message)

#### Docling Serve
**Description:** Uses Docling to process input documents connecting to your instance of Docling Serve.
**Inputs:** `file_path` (other), `path` (file), `api_headers` (NestedDict), `api_url` (str), `delete_server_file_after_processing` (bool), `docling_serve_opts` (NestedDict), `ignore_unspecified_files` (bool), `ignore_unsupported_extensions` (bool), `max_concurrency` (int), `max_poll_timeout` (float), `separator` (str), `silent_errors` (bool)
**Outputs:** `dataframe` (Message)

#### Export DoclingDocument
**Description:** Export DoclingDocument to markdown, html or other formats.
**Inputs:** `data_inputs` (other), `doc_key` (str), `export_format` (str) [options: Markdown, HTML, Plaintext, DocTags], `image_mode` (str) [options: placeholder, embedded], `md_image_placeholder` (str), `md_page_break_placeholder` (str)
**Outputs:** `data` (Message), `dataframe` (Message)

### DUCKDUCKGO (1 components)

#### DuckDuckGo Search
**Description:** Search the web using DuckDuckGo with customizable result limits
**Inputs:** `input_value` (str), `max_results` (int), `max_snippet_length` (int)
**Outputs:** `dataframe` (Message)

### ELASTIC (2 components)

#### Elasticsearch
**Description:** Elasticsearch Vector Store with with advanced, customizable search capabilities.
**Inputs:** `embedding` (other), `ingest_data` (other), `api_key` (str), `cloud_id` (str), `elasticsearch_url` (str), `index_name` (str), `number_of_results` (int), `password` (str), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: similarity, mmr], `should_cache_vector_store` (bool), `username` (str), `verify_certs` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### OpenSearch
**Description:** OpenSearch Vector Store with advanced, customizable search capabilities.
**Inputs:** `embedding` (other), `ingest_data` (other), `hybrid_search_query` (str), `index_name` (str), `number_of_results` (int), `opensearch_url` (str), `password` (str), `search_query` (query), `search_score_threshold` (float), `search_type` (str) [options: similarity, similarity_score_threshold, mmr], `should_cache_vector_store` (bool), `use_ssl` (bool), `username` (str), `verify_certs` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message), `vectorstoreconnection` (Message)

### EMBEDDINGS (2 components)

#### Embedding Similarity
**Description:** Compute selected form of similarity between two embedding vectors.
**Inputs:** `embedding_vectors` (other), `similarity_metric` (str) [options: Cosine Similarity, Euclidean Distance, Manhattan Distance]
**Outputs:** `similarity_data` (Message)

#### Text Embedder
**Description:** Generate embeddings for a given message using the specified embedding model.
**Inputs:** `embedding_model` (other), `message` (str)
**Outputs:** `embeddings` (Message)

### EXA (1 components)

#### Exa Search
**Description:** Exa Search toolkit for search and content retrieval
**Inputs:** `metaphor_api_key` (str), `search_num_results` (int), `similar_num_results` (int), `use_autoprompt` (bool)
**Outputs:** `tools` (Message)

### FIRECRAWL (4 components)

#### Firecrawl Crawl API
**Description:** Crawls a URL and returns the results.
**Inputs:** `crawlerOptions` (other), `scrapeOptions` (other), `api_key` (str), `idempotency_key` (str), `timeout` (int), `url` (str)
**Outputs:** `data` (Message)

#### Firecrawl Extract API
**Description:** Extracts data from a URL.
**Inputs:** `schema` (other), `api_key` (str), `enable_web_search` (bool), `prompt` (str), `urls` (str)
**Outputs:** `data` (Message)

#### Firecrawl Map API
**Description:** Maps a URL and returns the results.
**Inputs:** `api_key` (str), `ignore_sitemap` (bool), `include_subdomains` (bool), `sitemap_only` (bool), `urls` (str)
**Outputs:** `data` (Message)

#### Firecrawl Scrape API
**Description:** Scrapes a URL and returns the results.
**Inputs:** `extractorOptions` (other), `scrapeOptions` (other), `api_key` (str), `timeout` (int), `url` (str)
**Outputs:** `data` (Message)

### GIT (2 components)

#### Git
**Description:** Load and filter documents from a local or remote Git repository. Use a local repo path or clone from a remote URL.
**Inputs:** `branch` (str), `clone_url` (str), `content_filter` (str), `file_filter` (str), `repo_path` (str), `repo_source` (str) [options: Local, Remote]
**Outputs:** `data` (Message)

#### GitExtractor
**Description:** Analyzes a Git repository and returns file contents and complete repository information
**Inputs:** `repository_url` (str)
**Outputs:** `text_based_file_contents` (Message), `directory_structure` (Message), `repository_info` (Message), `statistics` (Message), `files_content` (Message)

### GLEAN (1 components)

#### Glean Search API
**Description:** Search using Glean's API.
**Inputs:** `glean_access_token` (str), `glean_api_url` (str), `page_size` (int), `query` (str), `request_options` (NestedDict)
**Outputs:** `dataframe` (Message)

### GOOGLE (8 components)

#### Gmail Loader
**Description:** Loads emails from Gmail using provided credentials.
**Inputs:** `json_string` (str), `label_ids` (str), `max_results` (str)
**Outputs:** `data` (Message)

#### BigQuery
**Description:** Execute SQL queries on Google BigQuery.
**Inputs:** `service_account_json_file` (file), `clean_query` (bool), `query` (str)
**Outputs:** `query_results` (Message)

#### Google Drive Loader
**Description:** Loads documents from Google Drive using provided credentials.
**Inputs:** `document_id` (str), `json_string` (str)
**Outputs:** `docs` (Message)

#### Google Drive Search
**Description:** Searches Google Drive files using provided credentials and query parameters.
**Inputs:** `query_item` (str) [options: name, fullText, mimeType, modifiedTime, viewedByMeTime, trashed, starred, parents, owners, writers, readers, sharedWithMe, createdTime, properties, appProperties, visibility, shortcutDetails.targetId], `query_string` (str), `search_term` (str), `token_string` (str), `valid_operator` (str) [options: contains, =, !=, <=, <, >, >=, in, has]
**Outputs:** `doc_urls` (Message), `doc_ids` (Message), `doc_titles` (Message), `Data` (Message)

#### Google Generative AI
**Description:** Generate text using Google Generative AI.
**Inputs:** `api_key` (str), `input_value` (str), `max_output_tokens` (int), `model_name` (str) [options: gemini-1.5-pro, gemini-1.5-flash, gemini-1.5-flash-8b, gemini-2.5-pro, gemini-2.5-flash, gemini-2.5-flash-lite, gemini-2.0-flash-lite, gemini-2.0-flash, gemini-exp-1206, gemini-2.0-flash-thinking-exp-01-21, learnlm-1.5-pro-experimental, gemma-2-2b, gemma-2-9b, gemma-2-27b], `n` (int), `stream` (bool), `system_message` (str), `temperature` (slider), `tool_model_enabled` (bool), `top_k` (int), `top_p` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Google Generative AI Embeddings
**Description:** Connect to Google's generative AI embeddings service using the GoogleGenerativeAIEmbeddings class, found in the langchain-google-genai package.
**Inputs:** `api_key` (str), `model_name` (str)
**Outputs:** `embeddings` (Message)

#### Google OAuth Token
**Description:** Generates a JSON string with your Google OAuth token.
**Inputs:** `oauth_credentials` (file), `scopes` (str)
**Outputs:** `output` (Message)

#### Google Search API
**Description:** Call Google Search API and return results as a DataFrame.
**Inputs:** `google_api_key` (str), `google_cse_id` (str), `input_value` (str), `k` (int)
**Outputs:** `results` (Message)

### GROQ (1 components)

#### Groq
**Description:** Generate text using Groq.
**Inputs:** `api_key` (str), `base_url` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: gemma2-9b-it, llama-3.3-70b-versatile, llama-3.1-8b-instant, llama-guard-3-8b, llama3-70b-8192, llama3-8b-8192, meta-llama/llama-4-scout-17b-16e-instruct, meta-llama/llama-4-maverick-17b-128e-instruct, qwen-qwq-32b, qwen-2.5-coder-32b, qwen-2.5-32b, deepseek-r1-distill-qwen-32b, deepseek-r1-distill-llama-70b, llama-3.3-70b-specdec, llama-3.2-1b-preview, llama-3.2-3b-preview, llama-3.2-11b-vision-preview, llama-3.2-90b-vision-preview, allam-2-7b], `n` (int), `stream` (bool), `system_message` (str), `temperature` (slider), `tool_model_enabled` (bool)
**Outputs:** `text_output` (Message), `model_output` (Message)

### HELPERS (7 components)

#### Calculator
**Description:** Perform basic arithmetic operations on a given expression.
**Inputs:** `expression` (str)
**Outputs:** `result` (Message)

#### Create List
**Description:** Creates a list of texts.
**Inputs:** `texts` (str)
**Outputs:** `list` (Message), `dataframe` (Message)

#### Current Date
**Description:** Returns the current date and time in the selected timezone.
**Inputs:** `timezone` (str) [options: Asia/Pyongyang, Pacific/Norfolk, America/Argentina/Ushuaia, Asia/Sakhalin, Etc/UTC, America/Santa_Isabel, Chile/Continental, Australia/South, America/Argentina/San_Juan, Africa/Djibouti, Europe/Zagreb, America/Shiprock, America/Panama, Asia/Nicosia, America/Cayenne, Europe/Saratov, Africa/Ceuta, Africa/Ouagadougou, Asia/Ashgabat, Arctic/Longyearbyen, Asia/Hovd, GB, MST7MDT, Australia/Lindeman, Europe/San_Marino, Africa/Dar_es_Salaam, America/Indiana/Winamac, Australia/Adelaide, Pacific/Kiritimati, Asia/Singapore, America/Nome, Europe/Mariehamn, Asia/Kabul, Singapore, Pacific/Fakaofo, Pacific/Kosrae, Australia/West, Asia/Jayapura, NZ, Atlantic/Bermuda, Asia/Qostanay, US/Aleutian, America/Antigua, Asia/Dhaka, Asia/Aqtau, America/Cuiaba, Europe/Copenhagen, Africa/Timbuktu, Asia/Anadyr, Europe/Andorra, Africa/Nairobi, America/Los_Angeles, Africa/Johannesburg, Etc/GMT0, America/Argentina/San_Luis, Etc/GMT, Europe/Berlin, Europe/Istanbul, Europe/Dublin, Africa/Douala, Etc/Universal, America/Chihuahua, Canada/Saskatchewan, US/Central, WET, Etc/GMT-5, Pacific/Tongatapu, Etc/GMT-8, America/Guayaquil, Africa/Lubumbashi, Africa/Tripoli, Asia/Kuching, America/New_York, Etc/GMT-9, Asia/Novokuznetsk, US/Arizona, America/Montserrat, Pacific/Funafuti, America/Thunder_Bay, Asia/Brunei, Asia/Yekaterinburg, America/Nipigon, America/Campo_Grande, Etc/GMT-11, Asia/Ashkhabad, America/Miquelon, America/Rainy_River, Asia/Dacca, Africa/Sao_Tome, America/Fort_Nelson, America/Ojinaga, America/Hermosillo, America/Dominica, America/Resolute, America/Santiago, Asia/Amman, Etc/GMT-0, Africa/Niamey, Africa/Bangui, America/North_Dakota/Beulah, Africa/Juba, Asia/Oral, Asia/Kolkata, Asia/Makassar, Eire, Pacific/Ponape, Africa/Porto-Novo, America/Rio_Branco, America/Thule, America/La_Paz, Etc/GMT+8, Indian/Antananarivo, America/St_Barthelemy, America/Curacao, America/Port_of_Spain, Europe/Ulyanovsk, Atlantic/Faeroe, America/Indiana/Indianapolis, America/Indiana/Petersburg, Iceland, America/Guadeloupe, Israel, Pacific/Port_Moresby, Asia/Vientiane, Asia/Dili, Pacific/Guam, Asia/Yerevan, Brazil/East, Europe/Nicosia, America/Guatemala, America/Punta_Arenas, Asia/Tashkent, Antarctica/Mawson, Jamaica, Asia/Katmandu, Africa/Luanda, America/Indiana/Marengo, Europe/Kirov, Asia/Tbilisi, Europe/Vatican, Asia/Bangkok, Asia/Urumqi, America/Caracas, America/Creston, Europe/Zaporozhye, ROK, Cuba, Antarctica/Macquarie, Europe/Volgograd, Pacific/Honolulu, America/Marigot, America/Bahia, America/Winnipeg, Asia/Dubai, America/Lower_Princes, America/Bogota, Indian/Christmas, Australia/Melbourne, Asia/Calcutta, America/Cancun, America/Porto_Velho, America/Costa_Rica, Europe/Tiraspol, Etc/GMT-3, Europe/Kyiv, Etc/GMT-2, Libya, Indian/Comoro, America/Dawson, Atlantic/Jan_Mayen, Asia/Bahrain, Japan, EST5EDT, Pacific/Guadalcanal, America/Atka, Africa/Windhoek, Asia/Karachi, Europe/Budapest, America/Montreal, Europe/Kiev, Europe/Vilnius, Indian/Chagos, Asia/Qyzylorda, Asia/Krasnoyarsk, Antarctica/Syowa, Kwajalein, America/Indiana/Vincennes, Asia/Omsk, Europe/Rome, America/Toronto, Etc/GMT+12, America/Fortaleza, America/Catamarca, America/Guyana, Europe/Podgorica, America/Jamaica, Pacific/Pohnpei, America/Halifax, Asia/Yakutsk, Australia/Eucla, US/Alaska, Europe/Vaduz, Africa/Harare, Africa/Lome, Africa/Lagos, America/Kentucky/Louisville, Asia/Seoul, Pacific/Nauru, Europe/Luxembourg, Asia/Ulan_Bator, Greenwich, Australia/Victoria, Europe/Moscow, Atlantic/St_Helena, Australia/North, Asia/Istanbul, America/Lima, America/Swift_Current, America/Cambridge_Bay, Europe/Monaco, Europe/Ljubljana, America/St_Kitts, Pacific/Palau, Asia/Chungking, America/Port-au-Prince, EST, Africa/Bujumbura, Etc/GMT+7, Europe/Amsterdam, Indian/Mayotte, Antarctica/Palmer, Asia/Kathmandu, Asia/Manila, Pacific/Kwajalein, Africa/Addis_Ababa, Etc/Zulu, Etc/GMT-14, Europe/Riga, America/Louisville, Asia/Baghdad, Europe/Belgrade, Europe/Chisinau, US/Indiana-Starke, Asia/Thimbu, Canada/Eastern, Pacific/Yap, Asia/Riyadh, Europe/Tallinn, America/Ciudad_Juarez, America/Moncton, Africa/Bissau, Africa/Bamako, MET, America/St_Lucia, America/Regina, PRC, Pacific/Wake, America/Argentina/Mendoza, Asia/Beirut, US/Hawaii, Pacific/Enderbury, Australia/Canberra, America/Godthab, Asia/Magadan, GMT-0, America/Whitehorse, America/Bahia_Banderas, Europe/Athens, Etc/GMT+5, Europe/Kaliningrad, Pacific/Auckland, Portugal, Asia/Harbin, GB-Eire, America/Argentina/Catamarca, Etc/GMT-12, Australia/Darwin, Pacific/Efate, Africa/Cairo, Africa/El_Aaiun, Asia/Phnom_Penh, America/Sitka, Indian/Mauritius, Africa/Abidjan, Asia/Choibalsan, America/Anguilla, America/Boise, Pacific/Easter, Pacific/Apia, Europe/Jersey, Mexico/General, Poland, Etc/GMT-7, Indian/Mahe, America/Monterrey, Africa/Asmara, America/Santarem, Asia/Thimphu, Etc/GMT+0, America/Kentucky/Monticello, Australia/Sydney, Asia/Kashgar, America/Danmarkshavn, Etc/GMT-4, Asia/Tel_Aviv, America/Indiana/Vevay, Europe/Belfast, Asia/Novosibirsk, Europe/Madrid, Europe/Minsk, GMT0, Pacific/Marquesas, Hongkong, Etc/GMT+11, America/Tortola, Asia/Muscat, Factory, Indian/Cocos, Pacific/Chatham, America/Chicago, America/Blanc-Sablon, America/Scoresbysund, Asia/Famagusta, America/Argentina/La_Rioja, Etc/GMT+2, America/Recife, America/Matamoros, America/Noronha, America/Maceio, Mexico/BajaNorte, America/Rosario, Europe/Oslo, Antarctica/Troll, Asia/Tokyo, Asia/Tomsk, Europe/Bucharest, Pacific/Tahiti, America/Araguaina, Canada/Atlantic, America/St_Vincent, Asia/Tehran, Africa/Kinshasa, America/Nuuk, Asia/Qatar, US/East-Indiana, America/Jujuy, America/Mexico_City, Asia/Ulaanbaatar, Africa/Monrovia, Asia/Vladivostok, Europe/Warsaw, Canada/Pacific, Africa/Libreville, Asia/Ujung_Pandang, Atlantic/South_Georgia, Asia/Hebron, Pacific/Wallis, America/Belize, America/Edmonton, Africa/Mbabane, CET, Etc/GMT-1, Atlantic/Cape_Verde, Asia/Chongqing, Asia/Macau, Europe/Prague, America/Knox_IN, Africa/Malabo, Iran, America/Grenada, Asia/Kuala_Lumpur, America/Cordoba, Atlantic/Reykjavik, America/Boa_Vista, Etc/UCT, Pacific/Truk, America/Coyhaique, America/Merida, Asia/Hong_Kong, Australia/Currie, Australia/Yancowinna, America/Denver, Pacific/Galapagos, US/Mountain, Africa/Conakry, Mexico/BajaSur, Asia/Almaty, America/Yellowknife, America/St_Johns, America/Argentina/Cordoba, Africa/Blantyre, Africa/Accra, Europe/Busingen, Asia/Kuwait, Africa/Khartoum, Asia/Bishkek, Antarctica/DumontDUrville, Europe/Samara, Indian/Kerguelen, America/Adak, MST, Africa/Kigali, Atlantic/Canary, Asia/Aqtobe, America/Buenos_Aires, Europe/Bratislava, Africa/Casablanca, America/Martinique, UCT, Asia/Dushanbe, America/Vancouver, Africa/Algiers, Pacific/Pitcairn, GMT+0, America/Tijuana, Etc/GMT-6, America/Inuvik, America/Argentina/ComodRivadavia, Asia/Atyrau, America/Atikokan, Asia/Jakarta, Pacific/Majuro, Pacific/Chuuk, America/Havana, America/Dawson_Creek, America/Indiana/Tell_City, Pacific/Rarotonga, America/Cayman, America/Grand_Turk, Turkey, America/Sao_Paulo, Asia/Srednekolymsk, Pacific/Pago_Pago, Antarctica/McMurdo, Europe/Zurich, America/Kralendijk, America/Argentina/Jujuy, Pacific/Johnston, Asia/Ho_Chi_Minh, Europe/Tirane, Asia/Pontianak, Canada/Mountain, CST6CDT, America/Managua, America/Porto_Acre, America/North_Dakota/Center, Atlantic/Azores, Asia/Yangon, America/Nassau, America/Detroit, America/Juneau, Antarctica/Davis, Etc/GMT+6, Asia/Chita, America/Phoenix, Europe/Brussels, America/Anchorage, US/Eastern, Pacific/Midway, Antarctica/Rothera, Europe/Gibraltar, America/Glace_Bay, America/Montevideo, Asia/Irkutsk, Etc/GMT+10, Europe/Lisbon, NZ-CHAT, Asia/Barnaul, America/Fort_Wayne, UTC, America/Argentina/Tucuman, America/Puerto_Rico, Indian/Maldives, Pacific/Noumea, Australia/Queensland, Africa/Dakar, Europe/Stockholm, America/Goose_Bay, Asia/Damascus, Asia/Baku, America/Mendoza, Asia/Kamchatka, Asia/Shanghai, Europe/Isle_of_Man, Europe/Guernsey, Australia/Hobart, Africa/Freetown, Africa/Kampala, Pacific/Samoa, HST, America/North_Dakota/New_Salem, Asia/Macao, America/Asuncion, Zulu, US/Samoa, Australia/Perth, PST8PDT, America/Indiana/Knox, Africa/Ndjamena, Etc/GMT+1, Etc/GMT-13, Australia/LHI, Etc/GMT+4, America/Coral_Harbour, America/Belem, GMT, America/Pangnirtung, Africa/Gaborone, Canada/Yukon, Europe/Astrakhan, Atlantic/Stanley, W-SU, Australia/ACT, Europe/Malta, Pacific/Niue, ROC, Antarctica/Vostok, America/Virgin, Indian/Reunion, Africa/Nouakchott, America/Indianapolis, Africa/Mogadishu, Etc/GMT+9, Etc/Greenwich, Europe/London, Africa/Brazzaville, Canada/Central, EET, Asia/Aden, America/Tegucigalpa, America/Santo_Domingo, Pacific/Saipan, Asia/Samarkand, America/Eirunepe, Asia/Rangoon, Antarctica/South_Pole, America/Aruba, Etc/GMT+3, America/Mazatlan, Australia/Lord_Howe, Europe/Uzhgorod, Chile/EasterIsland, Africa/Lusaka, Antarctica/Casey, Australia/Brisbane, America/Rankin_Inlet, Asia/Taipei, America/Argentina/Buenos_Aires, America/Argentina/Rio_Gallegos, Pacific/Bougainville, Asia/Ust-Nera, Egypt, Etc/GMT-10, Australia/Tasmania, Canada/Newfoundland, America/St_Thomas, America/Barbados, Brazil/West, Pacific/Tarawa, Australia/NSW, America/Metlakatla, Pacific/Gambier, Brazil/DeNoronha, Australia/Broken_Hill, Africa/Maputo, America/El_Salvador, Atlantic/Madeira, Asia/Khandyga, Asia/Jerusalem, Africa/Asmera, Africa/Tunis, Africa/Maseru, Brazil/Acre, Asia/Saigon, Pacific/Kanton, America/Iqaluit, Europe/Simferopol, Asia/Colombo, Universal, America/Argentina/Salta, Europe/Vienna, Pacific/Fiji, America/Paramaribo, Africa/Banjul, Europe/Sarajevo, Europe/Skopje, America/Ensenada, Navajo, US/Pacific, Europe/Paris, America/Yakutat, Europe/Helsinki, America/Manaus, America/Menominee, Europe/Sofia, Atlantic/Faroe, Asia/Gaza, US/Michigan]
**Outputs:** `current_date` (Message)

#### ID Generator
**Description:** Generates a unique ID.
**Inputs:** `unique_id` (str)
**Outputs:** `id` (Message)

#### Message History
**Description:** Stores or retrieves stored chat messages from Langflow tables or an external memory.
**Inputs:** `memory` (other), `message` (str), `mode` (tab) [options: Retrieve, Store], `n_messages` (int), `order` (str) [options: Ascending, Descending], `sender` (str), `sender_name` (str), `sender_type` (str) [options: Machine, User, Machine and User], `session_id` (str), `template` (str)
**Outputs:** `messages_text` (Message), `dataframe` (Message)

#### Output Parser
**Description:** Transforms the output of an LLM into a specified format.
**Inputs:** `parser_type` (str) [options: CSV]
**Outputs:** `format_instructions` (Message), `output_parser` (Message)

#### Message Store
**Description:** Stores a chat message or text into Langflow tables or an external memory.
**Inputs:** `memory` (other), `message` (str), `sender` (str), `sender_name` (str), `session_id` (str)
**Outputs:** `stored_messages` (Message)

### HOMEASSISTANT (2 components)

#### Home Assistant Control
**Description:** A very simple tool to control Home Assistant devices. Only action (turn_on, turn_off, toggle) and entity_id need to be provided.
**Inputs:** `base_url` (str), `default_action` (str), `default_entity_id` (str), `ha_token` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### List Home Assistant States
**Description:** Retrieve states from Home Assistant. The agent only needs to specify 'filter_domain' (optional). Token and base_url are not exposed to the agent.
**Inputs:** `base_url` (str), `filter_domain` (str), `ha_token` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

### HUGGINGFACE (2 components)

#### Hugging Face
**Description:** Generate text using Hugging Face Inference APIs.
**Inputs:** `custom_model` (str), `huggingfacehub_api_token` (str), `inference_endpoint` (str), `input_value` (str), `max_new_tokens` (int), `model_id` (str) [options: meta-llama/Llama-3.3-70B-Instruct, mistralai/Mixtral-8x7B-Instruct-v0.1, mistralai/Mistral-7B-Instruct-v0.3, meta-llama/Llama-3.1-8B-Instruct, Qwen/Qwen2.5-Coder-32B-Instruct, Qwen/QwQ-32B-Preview, openai-community/gpt2, custom], `model_kwargs` (dict), `repetition_penalty` (float), `retry_attempts` (int), `stream` (bool), `system_message` (str), `task` (str) [options: text2text-generation, text-generation, summarization, translation], `temperature` (slider), `top_k` (int), `top_p` (float), `typical_p` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Hugging Face Embeddings Inference
**Description:** Generate embeddings using Hugging Face Text Embeddings Inference (TEI)
**Inputs:** `api_key` (str), `inference_endpoint` (str), `model_name` (str)
**Outputs:** `embeddings` (Message)

### IBM (2 components)

#### IBM watsonx.ai
**Description:** Generate text using IBM watsonx.ai foundation models.
**Inputs:** `api_key` (str), `frequency_penalty` (slider), `input_value` (str), `logit_bias` (str), `logprobs` (bool), `max_tokens` (int), `model_name` (str), `presence_penalty` (slider), `project_id` (str), `seed` (int), `stop_sequence` (str), `stream` (bool), `system_message` (str), `temperature` (slider), `top_logprobs` (int), `top_p` (slider), `url` (str) [options: https://us-south.ml.cloud.ibm.com, https://eu-de.ml.cloud.ibm.com, https://eu-gb.ml.cloud.ibm.com, https://au-syd.ml.cloud.ibm.com, https://jp-tok.ml.cloud.ibm.com, https://ca-tor.ml.cloud.ibm.com]
**Outputs:** `text_output` (Message), `model_output` (Message)

#### IBM watsonx.ai Embeddings
**Description:** Generate embeddings using IBM watsonx.ai models.
**Inputs:** `api_key` (str), `input_text` (bool), `model_name` (str), `project_id` (str), `truncate_input_tokens` (int), `url` (str) [options: https://us-south.ml.cloud.ibm.com, https://eu-de.ml.cloud.ibm.com, https://eu-gb.ml.cloud.ibm.com, https://au-syd.ml.cloud.ibm.com, https://jp-tok.ml.cloud.ibm.com, https://ca-tor.ml.cloud.ibm.com]
**Outputs:** `embeddings` (Message)

### ICOSACOMPUTING (1 components)

#### Combinatorial Reasoner
**Description:** Uses Combinatorial Optimization to construct an optimal prompt with embedded reasons. Sign up here:
https://forms.gle/oWNv2NKjBNaqqvCx6
**Inputs:** `model_name` (str) [options: gpt-4o-mini, gpt-4o, gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4-turbo, gpt-4-turbo-preview, gpt-4, gpt-3.5-turbo], `openai_api_key` (str), `password` (str), `prompt` (str), `username` (str)
**Outputs:** `optimized_prompt` (Message), `reasons` (Message)

### INPUT_OUTPUT (4 components)

#### Chat Input
**Description:** Get chat inputs from the Playground.
**Inputs:** `files` (file), `input_value` (str), `sender` (str) [options: Machine, User], `sender_name` (str), `session_id` (str), `should_store_message` (bool)
**Outputs:** `message` (Message)

#### Chat Output
**Description:** Display a chat message in the Playground.
**Inputs:** `input_value` (other), `data_template` (str), `sender` (str) [options: Machine, User], `sender_name` (str), `session_id` (str), `should_store_message` (bool)
**Outputs:** `message` (Message)

#### Text Input
**Description:** Get user text inputs.
**Inputs:** `input_value` (str)
**Outputs:** `text` (Message)

#### Text Output
**Description:** Sends text output via API.
**Inputs:** `input_value` (str)
**Outputs:** `text` (Message)

### JIGSAWSTACK (11 components)

#### AI Scraper
**Description:** Scrape any website instantly and get consistent structured data         in seconds without writing any css selector code
**Inputs:** `api_key` (str), `element_prompts` (str), `html` (str), `root_element_selector` (str), `url` (str)
**Outputs:** `scrape_results` (Message)

#### AI Web Search
**Description:** Effortlessly search the Web and get access to high-quality results powered with AI.
**Inputs:** `ai_overview` (bool), `api_key` (str), `query` (query), `safe_search` (str) [options: moderate, strict, off], `spell_check` (bool)
**Outputs:** `search_results` (Message), `content_text` (Message)

#### File Read
**Description:** Read any previously uploaded file seamlessly from         JigsawStack File Storage and use it in your AI applications.
**Inputs:** `api_key` (str), `key` (str)
**Outputs:** `file_path` (Message)

#### File Upload
**Description:** Store any file seamlessly on JigsawStack File Storage and use it in your AI applications.         Supports various file types including images, documents, and more.
**Inputs:** `file` (file), `api_key` (str), `key` (str), `overwrite` (bool), `temp_public_url` (bool)
**Outputs:** `file_upload_result` (Message)

#### Image Generation
**Description:** Generate an image based on the given text by employing AI models like Flux,         Stable Diffusion, and other top models.
**Inputs:** `api_key` (str), `aspect_ratio` (str), `file_store_key` (str), `guidance` (int), `height` (int), `negative_prompt` (str), `output_format` (str) [options: png, svg], `prompt` (str), `seed` (int), `steps` (int), `url` (str), `width` (int)
**Outputs:** `image_generation_results` (Message)

#### NSFW Detection
**Description:** Detect if image/video contains NSFW content
**Inputs:** `api_key` (str), `url` (str)
**Outputs:** `nsfw_result` (Message)

#### Object Detection
**Description:** Perform object detection on images using JigsawStack's Object Detection Model,         capable of image grounding, segmentation and computer use.
**Inputs:** `annotated_image` (bool), `api_key` (str), `features` (str) [options: object_detection, gui], `file_store_key` (str), `prompts` (str), `return_type` (str) [options: url, base64], `url` (str)
**Outputs:** `object_detection_results` (Message)

#### Sentiment Analysis
**Description:** Analyze sentiment of text using JigsawStack AI
**Inputs:** `api_key` (str), `text` (str)
**Outputs:** `sentiment_data` (Message), `sentiment_text` (Message)

#### Text to SQL
**Description:** Convert natural language to SQL queries using JigsawStack AI
**Inputs:** `api_key` (str), `file_store_key` (str), `prompt` (query), `sql_schema` (str)
**Outputs:** `sql_query` (Message)

#### Text Translate
**Description:** Translate text from one language to another with support for multiple text formats.
**Inputs:** `api_key` (str), `target_language` (str), `text` (str)
**Outputs:** `translation_results` (Message)

#### VOCR
**Description:** Extract data from any document type in a consistent structure with fine-tuned         vLLMs for the highest accuracy
**Inputs:** `api_key` (str), `file_store_key` (str), `page_range_end` (int), `page_range_start` (int), `prompts` (str), `url` (str)
**Outputs:** `vocr_results` (Message)

### KNOWLEDGE_BASES (2 components)

#### Knowledge Ingestion
**Description:** Create or update knowledge in Langflow.
**Inputs:** `input_df` (other), `allow_duplicates` (bool), `api_key` (str), `chunk_size` (int), `column_config` (table), `knowledge_base` (str)
**Outputs:** `dataframe_output` (Message)

#### Knowledge Retrieval
**Description:** Search and retrieve data from knowledge.
**Inputs:** `api_key` (str), `include_embeddings` (bool), `include_metadata` (bool), `knowledge_base` (str), `search_query` (str), `top_k` (int)
**Outputs:** `retrieve_data` (Message)

### LANGCHAIN_UTILITIES (26 components)

#### Character Text Splitter
**Description:** Split text by number of characters.
**Inputs:** `data_input` (other), `chunk_overlap` (int), `chunk_size` (int), `separator` (str)
**Outputs:** `data` (Message)

#### ConversationChain
**Description:** Chain to have a conversation and load context from memory.
**Inputs:** `llm` (other), `memory` (other), `input_value` (str)
**Outputs:** `text` (Message)

#### CSV Agent
**Description:** Construct a CSV agent from a CSV and tools.
**Inputs:** `llm` (other), `path` (file), `agent_description` (str), `agent_type` (str) [options: zero-shot-react-description, openai-functions, openai-tools], `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `pandas_kwargs` (dict), `verbose` (bool)
**Outputs:** `response` (Message), `agent` (Message)

#### Fake Embeddings
**Description:** Generate fake embeddings, useful for initial testing and connecting components.
**Inputs:** `dimensions` (int)
**Outputs:** `embeddings` (Message)

#### HTML Link Extractor
**Description:** Extract hyperlinks from HTML content.
**Inputs:** `data_input` (other), `drop_fragments` (bool), `kind` (str)
**Outputs:** `data` (Message)

#### JsonAgent
**Description:** Construct a json agent from an LLM and tools.
**Inputs:** `llm` (other), `path` (file), `agent_description` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

#### Prompt Hub
**Description:** Prompt Component that uses LangChain Hub prompts
**Inputs:** `langchain_api_key` (str), `langchain_hub_prompt` (str)
**Outputs:** `prompt` (Message)

#### Language Recursive Text Splitter
**Description:** Split text into chunks of a specified length based on language.
**Inputs:** `data_input` (other), `chunk_overlap` (int), `chunk_size` (int), `code_language` (str) [options: cpp, go, java, kotlin, js, ts, php, proto, python, rst, ruby, rust, scala, swift, markdown, latex, html, sol, csharp, cobol, c, lua, perl, haskell, elixir, powershell, visualbasic6]
**Outputs:** `data` (Message)

#### Semantic Text Splitter
**Description:** Split text into semantically meaningful chunks using semantic similarity.
**Inputs:** `data_inputs` (other), `embeddings` (other), `breakpoint_threshold_amount` (float), `breakpoint_threshold_type` (str) [options: percentile, standard_deviation, interquartile], `buffer_size` (int), `number_of_chunks` (int), `sentence_split_regex` (str)
**Outputs:** `chunks` (Message)

#### LLMCheckerChain
**Description:** Chain for question-answering with self-verification.
**Inputs:** `llm` (other), `input_value` (str)
**Outputs:** `text` (Message)

#### LLMMathChain
**Description:** Chain that interprets a prompt and executes python code to do math.
**Inputs:** `llm` (other), `input_value` (str)
**Outputs:** `text` (Message)

#### Natural Language Text Splitter
**Description:** Split text based on natural language boundaries, optimized for a specified language.
**Inputs:** `data_input` (other), `chunk_overlap` (int), `chunk_size` (int), `language` (str), `separator` (str)
**Outputs:** `data` (Message)

#### OpenAI Tools Agent
**Description:** Agent that uses tools via openai-tools.
**Inputs:** `chat_history` (other), `llm` (other), `tools` (other), `agent_description` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `system_prompt` (str), `user_prompt` (str), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

#### OpenAPI Agent
**Description:** Agent to interact with OpenAPI API.
**Inputs:** `llm` (other), `path` (file), `agent_description` (str), `allow_dangerous_requests` (bool), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

#### Recursive Character Text Splitter
**Description:** Split text trying to keep all related text together.
**Inputs:** `data_input` (other), `chunk_overlap` (int), `chunk_size` (int), `separators` (str)
**Outputs:** `data` (Message)

#### Retrieval QA
**Description:** Chain for question-answering querying sources from a retriever.
**Inputs:** `llm` (other), `memory` (other), `retriever` (other), `chain_type` (str) [options: Stuff, Map Reduce, Refine, Map Rerank], `input_value` (str), `return_source_documents` (bool)
**Outputs:** `text` (Message)

#### Runnable Executor
**Description:** Execute a runnable. It will try to guess the input and output keys.
**Inputs:** `runnable` (other), `input_key` (str), `input_value` (str), `output_key` (str), `use_stream` (bool)
**Outputs:** `text` (Message)

#### Self Query Retriever
**Description:** Retriever that uses a vector store and an LLM to generate the vector store queries.
**Inputs:** `attribute_infos` (other), `llm` (other), `query` (other), `vectorstore` (other), `document_content_description` (str)
**Outputs:** `documents` (Message)

#### Spider Web Crawler & Scraper
**Description:** Spider API for web crawling and scraping.
**Inputs:** `blacklist` (str), `depth` (int), `limit` (int), `metadata` (bool), `mode` (str) [options: scrape, crawl], `params` (dict), `readability` (bool), `request_timeout` (int), `spider_api_key` (str), `url` (str), `whitelist` (str)
**Outputs:** `content` (Message)

#### SQLAgent
**Description:** Construct an SQL agent from an LLM and tools.
**Inputs:** `extra_tools` (other), `llm` (other), `agent_description` (str), `database_uri` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `verbose` (bool)
**Outputs:** `response` (Message), `agent` (Message)

#### SQLDatabase
**Description:** SQL Database
**Inputs:** `uri` (str)
**Outputs:** `SQLDatabase` (Message)

#### Natural Language to SQL
**Description:** Generate SQL from natural language.
**Inputs:** `db` (other), `llm` (other), `input_value` (str), `prompt` (str), `top_k` (int)
**Outputs:** `text` (Message)

#### Tool Calling Agent
**Description:** An agent designed to utilize various tools seamlessly within workflows.
**Inputs:** `chat_history` (other), `llm` (other), `tools` (other), `agent_description` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `system_prompt` (str), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

#### VectorStoreInfo
**Description:** Information about a VectorStore
**Inputs:** `input_vectorstore` (other), `vectorstore_description` (str), `vectorstore_name` (str)
**Outputs:** `info` (Message)

#### VectorStoreRouterAgent
**Description:** Construct an agent from a Vector Store Router.
**Inputs:** `llm` (other), `vectorstores` (other), `agent_description` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

#### XML Agent
**Description:** Agent that uses tools formatting instructions as xml to the Language Model.
**Inputs:** `chat_history` (other), `llm` (other), `tools` (other), `agent_description` (str), `handle_parsing_errors` (bool), `input_value` (str), `max_iterations` (int), `system_prompt` (str), `user_prompt` (str), `verbose` (bool)
**Outputs:** `agent` (Message), `response` (Message)

### LANGWATCH (1 components)

#### LangWatch Evaluator
**Description:** Evaluates various aspects of language models using LangWatch's evaluation endpoints.
**Inputs:** `api_key` (str), `contexts` (str), `evaluator_name` (str), `expected_output` (str), `input` (str), `output` (str), `timeout` (int)
**Outputs:** `evaluation_result` (Message)

### LMSTUDIO (2 components)

#### LM Studio Embeddings
**Description:** Generate embeddings using LM Studio.
**Inputs:** `api_key` (str), `base_url` (str), `model` (str), `temperature` (float)
**Outputs:** `embeddings` (Message)

#### LM Studio
**Description:** Generate text using LM Studio Local LLMs.
**Inputs:** `api_key` (str), `base_url` (str), `input_value` (str), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str), `seed` (int), `stream` (bool), `system_message` (str), `temperature` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

### LOGIC (9 components)

#### If-Else
**Description:** Routes an input message to a corresponding output based on text comparison.
**Inputs:** `case_sensitive` (bool), `default_route` (str) [options: true_result, false_result], `false_case_message` (str), `input_text` (str), `match_text` (str), `max_iterations` (int), `operator` (str) [options: equals, not equals, contains, starts with, ends with, regex, less than, less than or equal, greater than, greater than or equal], `true_case_message` (str)
**Outputs:** `true_result` (Message), `false_result` (Message)

#### Condition
**Description:** Route Data object(s) based on a condition applied to a specified key, including boolean validation.
**Inputs:** `data_input` (other), `compare_value` (str), `key_name` (str), `operator` (str) [options: equals, not equals, contains, starts with, ends with, boolean validator]
**Outputs:** `true_output` (Message), `false_output` (Message)

#### Flow as Tool
**Description:** Construct a Tool from a function that runs the loaded Flow.
**Inputs:** `flow_name` (str), `return_direct` (bool), `tool_description` (str), `tool_name` (str)
**Outputs:** `api_build_tool` (Message)

#### Listen
**Description:** A component to listen for a notification.
**Inputs:** `context_key` (str)
**Outputs:** `data` (Message)

#### Loop
**Description:** Iterates over a list of Data objects, outputting one item at a time and aggregating results from loop inputs.
**Inputs:** `data` (other)
**Outputs:** `item` (Message), `done` (Message)

#### Notify
**Description:** A component to generate a notification to Get Notified component.
**Inputs:** `input_value` (other), `append` (bool), `context_key` (str)
**Outputs:** `result` (Message)

#### Pass
**Description:** Forwards the input message, unchanged.
**Inputs:** `ignored_message` (str), `input_message` (str)
**Outputs:** `output_message` (Message)

#### Run Flow
**Description:** Creates a tool component from a Flow that takes all its inputs and runs it.  
 **Select a Flow to use the tool mode**
**Inputs:** `flow_name_selected` (str), `session_id` (str)
**Outputs:** `flow_outputs_data` (Message), `flow_outputs_dataframe` (Message), `flow_outputs_message` (Message)

#### Sub Flow
**Description:** Generates a Component from a Flow, with all of its inputs, and 
**Inputs:** `flow_name` (str)
**Outputs:** `flow_outputs` (Message)

### MARITALK (1 components)

#### MariTalk
**Description:** Generates text using MariTalk LLMs.
**Inputs:** `api_key` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: sabia-2-small, sabia-2-medium], `stream` (bool), `system_message` (str), `temperature` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

### MEM0 (1 components)

#### Mem0 Chat Memory
**Description:** Retrieves and stores chat messages using Mem0 memory storage.
**Inputs:** `existing_memory` (other), `ingest_message` (str), `mem0_api_key` (str), `mem0_config` (NestedDict), `metadata` (dict), `openai_api_key` (str), `search_query` (str), `user_id` (str)
**Outputs:** `memory` (Message), `search_results` (Message)

### MILVUS (1 components)

#### Milvus
**Description:** Milvus vector store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `collection_description` (str), `collection_name` (str), `connection_args` (dict), `consistency_level` (str) [options: Bounded, Session, Strong, Eventual], `drop_old` (bool), `index_params` (dict), `number_of_results` (int), `password` (str), `primary_field` (str), `search_params` (dict), `search_query` (query), `should_cache_vector_store` (bool), `text_field` (str), `timeout` (float), `uri` (str), `vector_field` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### MISTRAL (2 components)

#### MistralAI
**Description:** Generates text using MistralAI LLMs.
**Inputs:** `api_key` (str), `input_value` (str), `max_concurrent_requests` (int), `max_retries` (int), `max_tokens` (int), `mistral_api_base` (str), `model_name` (str) [options: open-mixtral-8x7b, open-mixtral-8x22b, mistral-small-latest, mistral-medium-latest, mistral-large-latest, codestral-latest], `random_seed` (int), `safe_mode` (bool), `stream` (bool), `system_message` (str), `temperature` (float), `timeout` (int), `top_p` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### MistralAI Embeddings
**Description:** Generate embeddings using MistralAI models.
**Inputs:** `endpoint` (str), `max_concurrent_requests` (int), `max_retries` (int), `mistral_api_key` (str), `model` (str) [options: mistral-embed], `timeout` (int)
**Outputs:** `embeddings` (Message)

### MODELS (2 components)

#### Embedding Model
**Description:** Generate embeddings using a specified provider.
**Inputs:** `api_base` (str), `api_key` (str), `chunk_size` (int), `dimensions` (int), `max_retries` (int), `model` (str) [options: text-embedding-3-small, text-embedding-3-large, text-embedding-ada-002], `model_kwargs` (dict), `provider` (str) [options: OpenAI], `request_timeout` (float), `show_progress_bar` (bool)
**Outputs:** `embeddings` (Message)

#### Language Model
**Description:** Runs a language model given a specified provider.
**Inputs:** `api_key` (str), `input_value` (str), `model_name` (str) [options: gpt-4o-mini, gpt-4o, gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4-turbo, gpt-4-turbo-preview, gpt-4, gpt-3.5-turbo, gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-chat-latest, o1, o3-mini, o3, o3-pro, o4-mini, o4-mini-high], `provider` (str) [options: OpenAI, Anthropic, Google], `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### MONGODB (1 components)

#### MongoDB Atlas
**Description:** MongoDB Atlas Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `collection_name` (str), `db_name` (str), `enable_mtls` (bool), `filter_field` (str), `index_field` (str), `index_name` (str), `insert_mode` (str) [options: append, overwrite], `mongodb_atlas_client_cert` (str), `mongodb_atlas_cluster_uri` (str), `number_dimensions` (int), `number_of_results` (int), `quantization` (str) [options: scalar, binary], `search_query` (query), `should_cache_vector_store` (bool), `similarity` (str) [options: cosine, euclidean, dotProduct]
**Outputs:** `search_results` (Message), `dataframe` (Message)

### NEEDLE (1 components)

#### Needle Retriever
**Description:** A retriever that uses the Needle API to search collections.
**Inputs:** `collection_id` (str), `needle_api_key` (str), `query` (str), `top_k` (int)
**Outputs:** `result` (Message)

### NOTDIAMOND (1 components)

#### Not Diamond Router
**Description:** Call the right model at the right time with the world's most powerful AI model router.
**Inputs:** `models` (other), `api_key` (str), `hash_content` (bool), `input_value` (str), `preference_id` (str), `system_message` (str), `tradeoff` (str) [options: quality, cost, latency]
**Outputs:** `output` (Message), `selected_model` (Message)

### NOVITA (1 components)

#### Novita AI
**Description:** Generates text using Novita AI LLMs (OpenAI compatible).
**Inputs:** `output_parser` (other), `api_key` (str), `input_value` (str), `json_mode` (bool), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str) [options: deepseek/deepseek-r1, deepseek/deepseek_v3, meta-llama/llama-3.3-70b-instruct, meta-llama/llama-3.1-8b-instruct, meta-llama/llama-3.1-70b-instruct, mistralai/mistral-nemo, Sao10K/L3-8B-Stheno-v3.2, gryphe/mythomax-l2-13b, qwen/qwen-2.5-72b-instruct, meta-llama/llama-3-8b-instruct, microsoft/wizardlm-2-8x22b, google/gemma-2-9b-it, mistralai/mistral-7b-instruct, meta-llama/llama-3-70b-instruct, openchat/openchat-7b, nousresearch/hermes-2-pro-llama-3-8b, sao10k/l3-70b-euryale-v2.1, cognitivecomputations/dolphin-mixtral-8x22b, jondurbin/airoboros-l2-70b, nousresearch/nous-hermes-llama2-13b, teknium/openhermes-2.5-mistral-7b, sophosympatheia/midnight-rose-70b, meta-llama/llama-3.1-8b-instruct-max, sao10k/l3-8b-lunaris, qwen/qwen-2-vl-72b-instruct, meta-llama/llama-3.2-1b-instruct, meta-llama/llama-3.2-11b-vision-instruct, meta-llama/llama-3.2-3b-instruct, meta-llama/llama-3.1-8b-instruct-bf16, sao10k/l31-70b-euryale-v2.2, qwen/qwen-2-7b-instruct, qwen/qwen-2-72b-instruct], `seed` (int), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### NVIDIA (5 components)

#### NVIDIA
**Description:** Generates text using NVIDIA LLMs.
**Inputs:** `api_key` (str), `base_url` (str), `detailed_thinking` (bool), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: upstage/solar-10.7b-instruct, qwen/qwen2.5-coder-7b-instruct, mistralai/mixtral-8x7b-instruct-v0.1, zyphra/zamba2-7b-instruct, google/codegemma-7b, ibm/granite-3.0-3b-a800m-instruct, microsoft/kosmos-2, nv-mistralai/mistral-nemo-12b-instruct, microsoft/phi-3-medium-4k-instruct, abacusai/dracarys-llama-3.1-70b-instruct, google/codegemma-1.1-7b, snowflake/arctic, google/gemma-7b, nvidia/llama3-chatqa-1.5-8b, meta/llama-3.1-8b-instruct, ai21labs/jamba-1.5-large-instruct, microsoft/phi-3-mini-4k-instruct, microsoft/phi-3-vision-128k-instruct, ibm/granite-8b-code-instruct, nvidia/nemotron-mini-4b-instruct, baichuan-inc/baichuan2-13b-chat, tokyotech-llm/llama-3-swallow-70b-instruct-v0.1, seallms/seallm-7b-v2.5, mistralai/mamba-codestral-7b-v0.1, meta/llama-3.3-70b-instruct, microsoft/phi-3.5-vision-instruct, deepseek-ai/deepseek-coder-6.7b-instruct, meta/llama3-8b-instruct, nvidia/mistral-nemo-minitron-8b-8k-instruct, microsoft/phi-3-mini-128k-instruct, microsoft/phi-3-medium-128k-instruct, mistralai/mistral-large-2-instruct, microsoft/phi-3.5-mini-instruct, writer/palmyra-fin-70b-32k, nvidia/vila, nvidia/nemotron-4-340b-instruct, microsoft/phi-3.5-moe-instruct, microsoft/phi-3-small-128k-instruct, meta/codellama-70b, google/gemma-2-2b-it, writer/palmyra-med-70b, mediatek/breeze-7b-instruct, meta/llama3-70b-instruct, nvidia/neva-22b, google/gemma-2-27b-it, google/gemma-2-9b-it, meta/llama-3.2-11b-vision-instruct, rakuten/rakutenai-7b-instruct, mistralai/mathstral-7b-v0.1, nvidia/llama-3.1-nemotron-51b-instruct, nvidia/usdcode-llama-3.1-70b-instruct, meta/llama-3.2-3b-instruct, ibm/granite-34b-code-instruct, nvidia/llama-3.1-nemotron-70b-instruct, ibm/granite-3.0-8b-instruct, institute-of-science-tokyo/llama-3.1-swallow-8b-instruct-v0.1, meta/llama2-70b, meta/llama-3.1-405b-instruct, yentinglin/llama-3-taiwan-70b-instruct, thudm/chatglm3-6b, databricks/dbrx-instruct, microsoft/phi-3-small-8k-instruct, nvidia/usdcode-llama3-70b-instruct, meta/llama-3.1-70b-instruct, nvidia/llama-3.1-nemotron-70b-reward, nvidia/nemotron-4-mini-hindi-4b-instruct, qwen/qwen2-7b-instruct, mistralai/mistral-7b-instruct-v0.2, ai21labs/jamba-1.5-mini-instruct, mistralai/mistral-large, meta/llama-3.2-90b-vision-instruct, google/paligemma, meta/llama-3.2-1b-instruct, nvidia/llama3-chatqa-1.5-70b, rakuten/rakutenai-7b-chat, google/gemma-2b, qwen/qwen2.5-coder-32b-instruct, mistralai/mixtral-8x22b-instruct-v0.1, google/deplot, aisingapore/sea-lion-7b-instruct, mistralai/codestral-22b-instruct-v0.1, google/recurrentgemma-2b, adept/fuyu-8b, mistralai/mistral-7b-instruct-v0.3, institute-of-science-tokyo/llama-3.1-swallow-70b-instruct-v0.1, 01-ai/yi-large, writer/palmyra-med-70b-32k], `seed` (int), `stream` (bool), `system_message` (str), `temperature` (slider), `tool_model_enabled` (bool)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### NVIDIA Embeddings
**Description:** Generate embeddings using NVIDIA models.
**Inputs:** `base_url` (str), `model` (str) [options: nvidia/nv-embed-v1, snowflake/arctic-embed-I], `nvidia_api_key` (str), `temperature` (float)
**Outputs:** `embeddings` (Message)

#### NVIDIA Retriever Extraction
**Description:** Multi-modal data extraction from documents using NVIDIA's NeMo API.
**Inputs:** `file_path` (other), `path` (file), `api_key` (str), `base_url` (str), `caption_images` (bool), `chunk_overlap` (int), `chunk_size` (int), `dedup_images` (bool), `delete_server_file_after_processing` (bool), `extract_charts` (bool), `extract_images` (bool), `extract_infographics` (bool), `extract_tables` (bool), `extract_text` (bool), `filter_images` (bool), `high_resolution` (bool), `ignore_unspecified_files` (bool), `ignore_unsupported_extensions` (bool), `max_aspect_ratio` (float), `min_aspect_ratio` (float), `min_image_size` (int), `separator` (str), `silent_errors` (bool), `split_text` (bool), `text_depth` (str) [options: document, page, block, line, span]
**Outputs:** `dataframe` (Message)

#### NVIDIA Rerank
**Description:** Rerank documents using the NVIDIA API.
**Inputs:** `search_results` (other), `api_key` (str), `base_url` (str), `model` (str) [options: nv-rerank-qa-mistral-4b:1], `search_query` (str), `top_n` (int)
**Outputs:** `reranked_documents` (Message)

#### NVIDIA System-Assist
**Description:** (Windows only) Prompts NVIDIA System-Assist to interact with the NVIDIA GPU Driver. The user may query GPU specifications, state, and ask the NV-API to perform several GPU-editing acations. The prompt must be human-readable language.
**Inputs:** `prompt` (str)
**Outputs:** `response` (Message)

### OLIVYA (1 components)

#### Place Call
**Description:** A component to create an outbound call request from Olivya's platform.
**Inputs:** `api_key` (str), `conversation_history` (str), `first_message` (str), `from_number` (str), `system_prompt` (str), `to_number` (str)
**Outputs:** `output` (Message)

### OLLAMA (2 components)

#### Ollama
**Description:** Generate text using Ollama Local LLMs.
**Inputs:** `base_url` (str), `format` (str), `input_value` (str), `metadata` (dict), `mirostat` (str) [options: Disabled, Mirostat, Mirostat 2.0], `mirostat_eta` (float), `mirostat_tau` (float), `model_name` (str), `num_ctx` (int), `num_gpu` (int), `num_thread` (int), `repeat_last_n` (int), `repeat_penalty` (float), `stop_tokens` (str), `stream` (bool), `system` (str), `system_message` (str), `tags` (str), `temperature` (slider), `template` (str), `tfs_z` (float), `timeout` (int), `tool_model_enabled` (bool), `top_k` (int), `top_p` (float), `verbose` (bool)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Ollama Embeddings
**Description:** Generate embeddings using Ollama models.
**Inputs:** `base_url` (str), `model_name` (str)
**Outputs:** `embeddings` (Message)

### OPENAI (2 components)

#### OpenAI Embeddings
**Description:** Generate embeddings using OpenAI models.
**Inputs:** `chunk_size` (int), `client` (str), `default_headers` (dict), `default_query` (dict), `deployment` (str), `dimensions` (int), `embedding_ctx_length` (int), `max_retries` (int), `model` (str) [options: text-embedding-3-small, text-embedding-3-large, text-embedding-ada-002], `model_kwargs` (dict), `openai_api_base` (str), `openai_api_key` (str), `openai_api_type` (str), `openai_api_version` (str), `openai_organization` (str), `openai_proxy` (str), `request_timeout` (float), `show_progress_bar` (bool), `skip_empty` (bool), `tiktoken_enable` (bool), `tiktoken_model_name` (str)
**Outputs:** `embeddings` (Message)

#### OpenAI
**Description:** Generates text using OpenAI LLMs.
**Inputs:** `api_key` (str), `input_value` (str), `json_mode` (bool), `max_retries` (int), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str) [options: gpt-4o-mini, gpt-4o, gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4-turbo, gpt-4-turbo-preview, gpt-4, gpt-3.5-turbo, gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-chat-latest, o1, o3-mini, o3, o3-pro, o4-mini, o4-mini-high], `openai_api_base` (str), `seed` (int), `stream` (bool), `system_message` (str), `temperature` (slider), `timeout` (int)
**Outputs:** `text_output` (Message), `model_output` (Message)

### OPENROUTER (1 components)

#### OpenRouter
**Description:** OpenRouter provides unified access to multiple AI models from different providers through a single API.
**Inputs:** `api_key` (str), `app_name` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: Select a provider first], `provider` (str) [options: Loading providers...], `site_url` (str), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### PERPLEXITY (1 components)

#### Perplexity
**Description:** Generate text using Perplexity LLMs.
**Inputs:** `api_key` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: llama-3.1-sonar-small-128k-online, llama-3.1-sonar-large-128k-online, llama-3.1-sonar-huge-128k-online, llama-3.1-sonar-small-128k-chat, llama-3.1-sonar-large-128k-chat, llama-3.1-8b-instruct, llama-3.1-70b-instruct], `n` (int), `stream` (bool), `system_message` (str), `temperature` (slider), `top_p` (float)
**Outputs:** `text_output` (Message), `model_output` (Message)

### PGVECTOR (1 components)

#### PGVector
**Description:** PGVector Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `collection_name` (str), `number_of_results` (int), `pg_server_url` (str), `search_query` (query), `should_cache_vector_store` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### PINECONE (1 components)

#### Pinecone
**Description:** Pinecone Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `distance_strategy` (str) [options: Cosine, Euclidean, Dot Product], `index_name` (str), `namespace` (str), `number_of_results` (int), `pinecone_api_key` (str), `search_query` (query), `should_cache_vector_store` (bool), `text_key` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### PROCESSING (28 components)

#### Alter Metadata
**Description:** Adds/Removes Metadata Dictionary on inputs
**Inputs:** `input_value` (other), `metadata` (NestedDict), `remove_fields` (str), `text_in` (str)
**Outputs:** `data` (Message), `dataframe` (Message)

#### Batch Run
**Description:** Runs an LLM on each row of a DataFrame column. If no column is specified, all columns are used.
**Inputs:** `df` (other), `model` (other), `column_name` (str), `enable_metadata` (bool), `output_column_name` (str), `system_message` (str)
**Outputs:** `batch_results` (Message)

#### Combine Text
**Description:** Concatenate two text sources into a single text chunk using a specified delimiter.
**Inputs:** `delimiter` (str), `text1` (str), `text2` (str)
**Outputs:** `combined_text` (Message)

#### Type Convert
**Description:** Convert between different types (Message, Data, DataFrame)
**Inputs:** `input_data` (other), `output_type` (tab) [options: Message, Data, DataFrame]
**Outputs:** `message_output` (Message)

#### Create Data
**Description:** Dynamically create a Data with a specified number of fields.
**Inputs:** `number_of_fields` (int), `text_key` (str), `text_key_validator` (bool)
**Outputs:** `data` (Message)

#### Data Operations
**Description:** Perform various operations on a Data object.
**Inputs:** `data` (other), `append_update_data` (dict), `filter_key` (str), `filter_values` (dict), `operations` (sortableList) [options: {'name': 'Select Keys', 'icon': 'lasso-select'}, {'name': 'Literal Eval', 'icon': 'braces'}, {'name': 'Combine', 'icon': 'merge'}, {'name': 'Filter Values', 'icon': 'filter'}, {'name': 'Append or Update', 'icon': 'circle-plus'}, {'name': 'Remove Keys', 'icon': 'eraser'}, {'name': 'Rename Keys', 'icon': 'pencil-line'}], `operator` (str) [options: equals, not equals, contains, starts with, ends with], `remove_keys_input` (str), `rename_keys_input` (dict), `select_keys_input` (str)
**Outputs:** `data_output` (Message)

#### Data → DataFrame
**Description:** Converts one or multiple Data objects into a DataFrame. Each Data object corresponds to one row. Fields from `.data` become columns, and the `.text` (if present) is placed in a 'text' column.
**Inputs:** `data_list` (other)
**Outputs:** `dataframe` (Message)

#### DataFrame Operations
**Description:** Perform various operations on a DataFrame.
**Inputs:** `df` (other), `ascending` (bool), `column_name` (str), `columns_to_select` (str), `filter_operator` (str) [options: equals, not equals, contains, starts with, ends with, greater than, less than], `filter_value` (str), `new_column_name` (str), `new_column_value` (str), `num_rows` (int), `operation` (sortableList) [options: {'name': 'Add Column', 'icon': 'plus'}, {'name': 'Drop Column', 'icon': 'minus'}, {'name': 'Filter', 'icon': 'filter'}, {'name': 'Head', 'icon': 'arrow-up'}, {'name': 'Rename Column', 'icon': 'pencil'}, {'name': 'Replace Value', 'icon': 'replace'}, {'name': 'Select Columns', 'icon': 'columns'}, {'name': 'Sort', 'icon': 'arrow-up-down'}, {'name': 'Tail', 'icon': 'arrow-down'}, {'name': 'Drop Duplicates', 'icon': 'copy-x'}], `replace_value` (str), `replacement_value` (str)
**Outputs:** `output` (Message)

#### Extract Key
**Description:** Extract a specific key from a Data object or a list of Data objects and return the extracted value(s) as Data object(s).
**Inputs:** `data_input` (other), `key` (str)
**Outputs:** `extracted_data` (Message)

#### Filter Data
**Description:** Filters a Data object based on a list of keys.
**Inputs:** `data` (other), `filter_criteria` (str)
**Outputs:** `filtered_data` (Message)

#### Filter Values
**Description:** Filter a list of data items based on a specified key, filter value, and comparison operator. Check advanced options to select match comparision.
**Inputs:** `input_data` (other), `filter_key` (str), `filter_value` (str), `operator` (str) [options: equals, not equals, contains, starts with, ends with]
**Outputs:** `filtered_data` (Message)

#### JSON Cleaner
**Description:** Cleans the messy and sometimes incorrect JSON strings produced by LLMs so that they are fully compliant with the JSON spec.
**Inputs:** `json_str` (str), `normalize_unicode` (bool), `remove_control_chars` (bool), `validate_json` (bool)
**Outputs:** `output` (Message)

#### Smart Function
**Description:** Uses an LLM to generate a function for filtering or transforming structured data.
**Inputs:** `data` (other), `llm` (other), `filter_instruction` (str), `max_size` (int), `sample_size` (int)
**Outputs:** `filtered_data` (Message)

#### LLM Router
**Description:** Routes the input to the most appropriate LLM based on OpenRouter model specifications
**Inputs:** `judge_llm` (other), `models` (other), `fallback_to_first` (bool), `input_value` (str), `optimization` (str) [options: quality, speed, cost, balanced], `timeout` (int), `use_openrouter_specs` (bool)
**Outputs:** `output` (Message), `selected_model_info` (Message), `routing_decision` (Message)

#### Combine Data
**Description:** Combines data using different operations
**Inputs:** `data_inputs` (other), `operation` (str) [options: Concatenate, Append, Merge, Join]
**Outputs:** `combined_data` (Message)

#### Message to Data
**Description:** Convert a Message object to a Data object
**Inputs:** `message` (str)
**Outputs:** `data` (Message)

#### Data to Message
**Description:** Convert Data objects into Messages using any {field_name} from input data.
**Inputs:** `data` (other), `sep` (str), `template` (str)
**Outputs:** `text` (Message), `data_list` (Message)

#### Parse DataFrame
**Description:** Convert a DataFrame into plain text following a specified template. Each column in the DataFrame is treated as a possible template key, e.g. {col_name}.
**Inputs:** `df` (other), `sep` (str), `template` (str)
**Outputs:** `text` (Message)

#### Parse JSON
**Description:** Convert and extract JSON fields.
**Inputs:** `input_value` (other), `query` (str)
**Outputs:** `filtered_data` (Message)

#### Parser
**Description:** Extracts text using a template.
**Inputs:** `input_data` (other), `mode` (tab) [options: Parser, Stringify], `pattern` (str), `sep` (str)
**Outputs:** `parsed_text` (Message)

#### Prompt Template
**Description:** Create a prompt template with dynamic variables.
**Inputs:** `template` (prompt), `tool_placeholder` (str)
**Outputs:** `prompt` (Message)

#### Python Interpreter
**Description:** Run Python code with optional imports. Use print() to see the output.
**Inputs:** `global_imports` (str), `python_code` (str)
**Outputs:** `results` (Message)

#### Regex Extractor
**Description:** Extract patterns from text using regular expressions.
**Inputs:** `input_text` (str), `pattern` (str)
**Outputs:** `data` (Message), `text` (Message)

#### Save File
**Description:** Save data to a local file in the selected format.
**Inputs:** `input` (other), `file_format` (str) [options: csv, excel, json, markdown, txt], `file_name` (str)
**Outputs:** `message` (Message)

#### Select Data
**Description:** Select a single data from a list of data.
**Inputs:** `data_list` (other), `data_index` (int)
**Outputs:** `selected_data` (Message)

#### Split Text
**Description:** Split text into chunks based on specified criteria.
**Inputs:** `data_inputs` (other), `chunk_overlap` (int), `chunk_size` (int), `keep_separator` (str) [options: False, True, Start, End], `separator` (str), `text_key` (str)
**Outputs:** `dataframe` (Message)

#### Structured Output
**Description:** Uses an LLM to generate structured data. Ideal for extraction and consistency.
**Inputs:** `llm` (other), `input_value` (str), `output_schema` (table), `schema_name` (str), `system_prompt` (str)
**Outputs:** `structured_output` (Message), `dataframe_output` (Message)

#### Update Data
**Description:** Dynamically update or append data with the specified fields.
**Inputs:** `old_data` (other), `number_of_fields` (int), `text_key` (str), `text_key_validator` (bool)
**Outputs:** `data` (Message)

### QDRANT (1 components)

#### Qdrant
**Description:** Qdrant Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `api_key` (str), `collection_name` (str), `content_payload_key` (str), `distance_func` (str) [options: Cosine, Euclidean, Dot Product], `grpc_port` (int), `host` (str), `metadata_payload_key` (str), `number_of_results` (int), `path` (str), `port` (int), `prefix` (str), `search_query` (query), `should_cache_vector_store` (bool), `timeout` (int), `url` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### REDIS (2 components)

#### Redis
**Description:** Implementation of Vector Store using Redis
**Inputs:** `embedding` (other), `ingest_data` (other), `number_of_results` (int), `redis_index_name` (str), `redis_server_url` (str), `schema` (str), `search_query` (query), `should_cache_vector_store` (bool)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### Redis Chat Memory
**Description:** Retrieves and store chat messages from Redis.
**Inputs:** `database` (str), `host` (str), `key_prefix` (str), `password` (str), `port` (int), `session_id` (str), `username` (str)
**Outputs:** `memory` (Message)

### SAMBANOVA (1 components)

#### SambaNova
**Description:** Generate text using Sambanova LLMs.
**Inputs:** `api_key` (str), `base_url` (str), `input_value` (str), `max_tokens` (int), `model_name` (str) [options: Meta-Llama-3.3-70B-Instruct, Meta-Llama-3.1-8B-Instruct, Meta-Llama-3.1-70B-Instruct, Meta-Llama-3.1-405B-Instruct, DeepSeek-R1-Distill-Llama-70B, DeepSeek-R1, Meta-Llama-3.2-1B-Instruct, Meta-Llama-3.2-3B-Instruct, Llama-3.2-11B-Vision-Instruct, Llama-3.2-90B-Vision-Instruct, Qwen2.5-Coder-32B-Instruct, Qwen2.5-72B-Instruct, QwQ-32B-Preview, Qwen2-Audio-7B-Instruct], `stream` (bool), `system_message` (str), `temperature` (slider), `top_p` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### SCRAPEGRAPH (3 components)

#### ScrapeGraph Markdownify API
**Description:** Given a URL, it will return the markdownified content of the website.
**Inputs:** `api_key` (str), `url` (str)
**Outputs:** `data` (Message)

#### ScrapeGraph Search API
**Description:** Given a search prompt, it will return search results using ScrapeGraph's search functionality.
**Inputs:** `api_key` (str), `user_prompt` (str)
**Outputs:** `data` (Message)

#### ScrapeGraph Smart Scraper API
**Description:** Given a URL, it will return the structured data of the website.
**Inputs:** `api_key` (str), `prompt` (str), `url` (str)
**Outputs:** `data` (Message)

### SEARCHAPI (1 components)

#### SearchApi
**Description:** Calls the SearchApi API with result limiting. Supports Google, Bing and DuckDuckGo.
**Inputs:** `api_key` (str), `engine` (str) [options: google, bing, duckduckgo], `input_value` (str), `max_results` (int), `max_snippet_length` (int), `search_params` (dict)
**Outputs:** `dataframe` (Message)

### SERPAPI (1 components)

#### Serp Search API
**Description:** Call Serp Search API with result limiting
**Inputs:** `input_value` (str), `max_results` (int), `max_snippet_length` (int), `search_params` (dict), `serpapi_api_key` (str)
**Outputs:** `data` (Message), `text` (Message)

### SERPER (1 components)

#### Serper Google Search API
**Description:** Calls the Serper.dev Google Search API and fetches the results.
**Inputs:** `input_value` (str), `k` (int), `serper_api_key` (str)
**Outputs:** `results` (Message)

### SUPABASE (1 components)

#### Supabase
**Description:** Supabase Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `number_of_results` (int), `query_name` (str), `search_query` (query), `should_cache_vector_store` (bool), `supabase_service_key` (str), `supabase_url` (str), `table_name` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### TAVILY (2 components)

#### Tavily Extract API
**Description:** **Tavily Extract** extract raw content from URLs.
**Inputs:** `api_key` (str), `extract_depth` (str) [options: basic, advanced], `include_images` (bool), `urls` (str)
**Outputs:** `dataframe` (Message)

#### Tavily Search API
**Description:** **Tavily Search** is a search engine optimized for LLMs and RAG,         aimed at efficient, quick, and persistent search results.
**Inputs:** `api_key` (str), `chunks_per_source` (int), `days` (int), `exclude_domains` (str), `include_answer` (bool), `include_domains` (str), `include_images` (bool), `include_raw_content` (bool), `max_results` (int), `query` (str), `search_depth` (str) [options: basic, advanced], `time_range` (str) [options: day, week, month, year], `topic` (str) [options: general, news]
**Outputs:** `dataframe` (Message)

### TOOLS (10 components)

#### Calculator
**Description:** Perform basic arithmetic operations on a given expression.
**Inputs:** `expression` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Python Code Structured
**Description:** structuredtool dataclass code to tool
**Inputs:** `global_variables` (dict), `return_direct` (bool), `tool_code` (str), `tool_description` (str), `tool_function` (str), `tool_name` (str)
**Outputs:** `result_tool` (Message)

#### Python REPL
**Description:** A tool for running Python code in a REPL environment.
**Inputs:** `description` (str), `global_imports` (str), `name` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Search API
**Description:** Call the searchapi.io API with result limiting
**Inputs:** `api_key` (str), `engine` (str), `input_value` (str), `max_results` (int), `max_snippet_length` (int), `search_params` (dict)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### SearXNG Search
**Description:** A component that searches for tools using SearXNG.
**Inputs:** `categories` (str), `language` (str), `max_results` (int), `url` (str)
**Outputs:** `result_tool` (Message)

#### Serp Search API
**Description:** Call Serp Search API with result limiting
**Inputs:** `input_value` (str), `max_results` (int), `max_snippet_length` (int), `search_params` (dict), `serpapi_api_key` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Tavily Search API
**Description:** **Tavily Search API** is a search engine optimized for LLMs and RAG,         aimed at efficient, quick, and persistent search results. It can be used independently or as an agent tool.

Note: Check 'Advanced' for all options.

**Inputs:** `api_key` (str), `chunks_per_source` (int), `days` (int), `exclude_domains` (str), `include_answer` (bool), `include_domains` (str), `include_images` (bool), `include_raw_content` (bool), `max_results` (int), `query` (str), `search_depth` (str) [options: basic, advanced], `time_range` (str) [options: day, week, month, year], `topic` (str) [options: general, news]
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Wikidata API
**Description:** Performs a search using the Wikidata API.
**Inputs:** `query` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Wikipedia API
**Description:** Call Wikipedia API.
**Inputs:** `doc_content_chars_max` (int), `input_value` (str), `k` (int), `lang` (str), `load_all_available_meta` (bool)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

#### Yahoo! Finance
**Description:** Uses [yfinance](https://pypi.org/project/yfinance/) (unofficial package) to access financial data and market information from Yahoo! Finance.
**Inputs:** `method` (str) [options: get_info, get_news, get_actions, get_analysis, get_balance_sheet, get_calendar, get_cashflow, get_institutional_holders, get_recommendations, get_sustainability, get_major_holders, get_mutualfund_holders, get_insider_purchases, get_insider_transactions, get_insider_roster_holders, get_dividends, get_capital_gains, get_splits, get_shares, get_fast_info, get_sec_filings, get_recommendations_summary, get_upgrades_downgrades, get_earnings, get_income_stmt], `num_news` (int), `symbol` (str)
**Outputs:** `api_run_model` (Message), `api_build_tool` (Message)

### TWELVELABS (7 components)

#### Convert Astra DB to Pegasus Input
**Description:** Converts Astra DB search results to inputs compatible with TwelveLabs Pegasus.
**Inputs:** `astra_results` (other)
**Outputs:** `index_id` (Message), `video_id` (Message)

#### TwelveLabs Pegasus Index Video
**Description:** Index videos using TwelveLabs and add the video_id to metadata.
**Inputs:** `videodata` (other), `api_key` (str), `index_id` (str), `index_name` (str), `model_name` (str) [options: pegasus1.2]
**Outputs:** `indexed_data` (Message)

#### Split Video
**Description:** Split a video into multiple clips of specified duration.
**Inputs:** `videodata` (other), `clip_duration` (int), `include_original` (bool), `last_clip_handling` (str) [options: Truncate, Overlap Previous, Keep Short]
**Outputs:** `clips` (Message)

#### TwelveLabs Text Embeddings
**Description:** Generate embeddings using TwelveLabs text embedding models.
**Inputs:** `api_key` (str), `max_retries` (int), `model` (str) [options: Marengo-retrieval-2.7], `request_timeout` (float)
**Outputs:** `embeddings` (Message)

#### TwelveLabs Pegasus
**Description:** Chat with videos using TwelveLabs Pegasus API.
**Inputs:** `videodata` (other), `api_key` (str), `index_id` (str), `index_name` (str), `message` (str), `model_name` (str) [options: pegasus1.2], `temperature` (slider), `video_id` (str)
**Outputs:** `response` (Message), `processed_video_id` (Message)

#### TwelveLabs Video Embeddings
**Description:** Generate embeddings from videos using TwelveLabs video embedding models.
**Inputs:** `api_key` (str), `model_name` (str) [options: Marengo-retrieval-2.7], `request_timeout` (int)
**Outputs:** `embeddings` (Message)

#### Video File
**Description:** Load a video file in common video formats.
**Inputs:** `file_path` (file)
**Outputs:** `dataframe` (Message)

### UNSTRUCTURED (1 components)

#### Unstructured API
**Description:** Uses Unstructured.io API to extract clean text from raw source documents. Supports a wide range of file types.
**Inputs:** `file_path` (other), `path` (file), `api_key` (str), `api_url` (str), `chunking_strategy` (str) [options: , basic, by_title, by_page, by_similarity], `delete_server_file_after_processing` (bool), `ignore_unspecified_files` (bool), `ignore_unsupported_extensions` (bool), `separator` (str), `silent_errors` (bool), `unstructured_args` (NestedDict)
**Outputs:** `dataframe` (Message)

### UPSTASH (1 components)

#### Upstash
**Description:** Upstash Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `index_token` (str), `index_url` (str), `metadata_filter` (str), `namespace` (str), `number_of_results` (int), `search_query` (query), `should_cache_vector_store` (bool), `text_key` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### VECTARA (2 components)

#### Vectara
**Description:** Vectara Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `number_of_results` (int), `search_query` (query), `should_cache_vector_store` (bool), `vectara_api_key` (str), `vectara_corpus_id` (str), `vectara_customer_id` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

#### Vectara RAG
**Description:** Vectara's full end to end RAG
**Inputs:** `diversity_bias` (float), `filter` (str), `lexical_interpolation` (float), `max_results` (int), `prompt` (str) [options: vectara-summary-ext-24-05-sml, vectara-summary-ext-24-05-med-omni, vectara-summary-ext-24-05-large, vectara-summary-ext-24-05-med, vectara-summary-ext-v1.3.0], `reranker` (str) [options: mmr, rerank_multilingual_v1, none], `reranker_k` (int), `response_lang` (str) [options: auto, eng, spa, fra, zho, deu, hin, ara, por, ita, jpn, kor, rus, tur, fas, vie, tha, heb, nld, ind, pol, ukr, ron, swe, ces, ell, ben, msa, urd], `search_query` (str), `vectara_api_key` (str), `vectara_corpus_id` (str), `vectara_customer_id` (str)
**Outputs:** `answer` (Message)

### VECTORSTORES (1 components)

#### Local DB
**Description:** Local Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `allow_duplicates` (bool), `collection_name` (str), `existing_collections` (str), `limit` (int), `mode` (tab) [options: Ingest, Retrieve], `number_of_results` (int), `persist_directory` (str), `search_query` (str), `search_type` (str) [options: Similarity, MMR]
**Outputs:** `dataframe` (Message)

### VERTEXAI (2 components)

#### Vertex AI
**Description:** Generate text using Vertex AI LLMs.
**Inputs:** `credentials` (file), `input_value` (str), `location` (str), `max_output_tokens` (int), `max_retries` (int), `model_name` (str), `project` (str), `stream` (bool), `system_message` (str), `temperature` (float), `top_k` (int), `top_p` (float), `verbose` (bool)
**Outputs:** `text_output` (Message), `model_output` (Message)

#### Vertex AI Embeddings
**Description:** Generate embeddings using Google Cloud Vertex AI models.
**Inputs:** `credentials` (file), `location` (str), `max_output_tokens` (int), `max_retries` (int), `model_name` (str), `n` (int), `project` (str), `request_parallelism` (int), `stop_sequences` (str), `streaming` (bool), `temperature` (float), `top_k` (int), `top_p` (float)
**Outputs:** `embeddings` (Message)

### WEAVIATE (1 components)

#### Weaviate
**Description:** Weaviate Vector Store with search capabilities
**Inputs:** `embedding` (other), `ingest_data` (other), `api_key` (str), `index_name` (str), `number_of_results` (int), `search_by_text` (bool), `search_query` (query), `should_cache_vector_store` (bool), `text_key` (str), `url` (str)
**Outputs:** `search_results` (Message), `dataframe` (Message)

### WIKIPEDIA (2 components)

#### Wikidata
**Description:** Performs a search using the Wikidata API.
**Inputs:** `query` (str)
**Outputs:** `dataframe` (Message)

#### Wikipedia
**Description:** Call Wikipedia API.
**Inputs:** `doc_content_chars_max` (int), `input_value` (str), `k` (int), `lang` (str), `load_all_available_meta` (bool)
**Outputs:** `dataframe` (Message)

### WOLFRAMALPHA (1 components)

#### WolframAlpha API
**Description:** Enables queries to WolframAlpha for computational data, facts, and calculations across various topics, delivering structured responses.
**Inputs:** `app_id` (str), `input_value` (str)
**Outputs:** `dataframe` (Message)

### XAI (1 components)

#### xAI
**Description:** Generates text using xAI models like Grok.
**Inputs:** `api_key` (str), `base_url` (str), `input_value` (str), `json_mode` (bool), `max_tokens` (int), `model_kwargs` (dict), `model_name` (str) [options: grok-2-latest], `seed` (int), `stream` (bool), `system_message` (str), `temperature` (slider)
**Outputs:** `text_output` (Message), `model_output` (Message)

### YAHOOSEARCH (1 components)

#### Yahoo! Finance
**Description:** Uses [yfinance](https://pypi.org/project/yfinance/) (unofficial package) to access financial data and market information from Yahoo! Finance.
**Inputs:** `method` (str) [options: get_info, get_news, get_actions, get_analysis, get_balance_sheet, get_calendar, get_cashflow, get_institutional_holders, get_recommendations, get_sustainability, get_major_holders, get_mutualfund_holders, get_insider_purchases, get_insider_transactions, get_insider_roster_holders, get_dividends, get_capital_gains, get_splits, get_shares, get_fast_info, get_sec_filings, get_recommendations_summary, get_upgrades_downgrades, get_earnings, get_income_stmt], `num_news` (int), `symbol` (str)
**Outputs:** `dataframe` (Message)

### YOUTUBE (7 components)

#### YouTube Channel
**Description:** Retrieves detailed information and statistics about YouTube channels as a DataFrame.
**Inputs:** `api_key` (str), `channel_url` (str), `include_branding` (bool), `include_playlists` (bool), `include_statistics` (bool)
**Outputs:** `channel_df` (Message)

#### YouTube Comments
**Description:** Retrieves and analyzes comments from YouTube videos.
**Inputs:** `api_key` (str), `include_metrics` (bool), `include_replies` (bool), `max_results` (int), `sort_by` (str) [options: time, relevance], `video_url` (str)
**Outputs:** `comments` (Message)

#### YouTube Playlist
**Description:** Extracts all video URLs from a YouTube playlist.
**Inputs:** `playlist_url` (str)
**Outputs:** `video_urls` (Message)

#### YouTube Search
**Description:** Searches YouTube videos based on query.
**Inputs:** `api_key` (str), `include_metadata` (bool), `max_results` (int), `order` (str) [options: relevance, date, rating, title, viewCount], `query` (str)
**Outputs:** `results` (Message)

#### YouTube Trending
**Description:** Retrieves trending videos from YouTube with filtering options.
**Inputs:** `api_key` (str), `category` (str) [options: All, Film & Animation, Autos & Vehicles, Music, Pets & Animals, Sports, Travel & Events, Gaming, People & Blogs, Comedy, Entertainment, News & Politics, Education, Science & Technology, Nonprofits & Activism], `include_content_details` (bool), `include_statistics` (bool), `include_thumbnails` (bool), `max_results` (int), `region` (str) [options: Global, United States, Brazil, United Kingdom, India, Japan, South Korea, Germany, France, Canada, Australia, Spain, Italy, Mexico, Russia, Netherlands, Poland, Argentina]
**Outputs:** `trending_videos` (Message)

#### YouTube Video Details
**Description:** Retrieves detailed information and statistics about YouTube videos.
**Inputs:** `api_key` (str), `include_content_details` (bool), `include_statistics` (bool), `include_tags` (bool), `include_thumbnails` (bool), `video_url` (str)
**Outputs:** `video_data` (Message)

#### YouTube Transcripts
**Description:** Extracts spoken content from YouTube videos with multiple output options.
**Inputs:** `chunk_size_seconds` (int), `translation` (str) [options: , en, es, fr, de, it, pt, ru, ja, ko, hi, ar, id], `url` (str)
**Outputs:** `dataframe` (Message), `message` (Message), `data_output` (Message)

### ZEP (1 components)

#### Zep Chat Memory
**Description:** Retrieves and store chat messages from Zep.
**Inputs:** `api_base_path` (str) [options: api/v1, api/v2], `api_key` (str), `session_id` (str), `url` (str)
**Outputs:** `memory` (Message)