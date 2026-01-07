flowchart TD

%% =====================
%% FRONTEND & ENTRY
%% =====================
FE[Frontend UI<br/>(Upload / Select Campaign / Run DFMEA)]
FE -->|API Call| MAIN[main.py<br/>(Primary Orchestrator)]

%% =====================
%% CONFIG & LOGGING
%% =====================
MAIN --> LOGGER[logger.py<br/>Central Logging]
MAIN --> ENV[.env / Environment Variables]

%% =====================
%% FILE INGESTION
%% =====================
MAIN --> FILE_PARSER[file_parser.py<br/>Multi-format Parser]
FILE_PARSER -->|CSV/XLS| EXCEL_PARSER[excel_parser.py]
FILE_PARSER -->|PDF/DOCX/PPT| PDF_DOCX_PARSER[docx/pptx/pdf handlers]

FILE_PARSER --> SANITIZE[sanitize_mask.py]
FILE_PARSER --> SPRLL_EXTRACT[sprll_data_extractor.py]

%% =====================
%% DATA NORMALIZATION
%% =====================
FILE_PARSER --> SUBSYS_NORM[subsystem_normalizer.py]

%% =====================
%% AGENTIC PIPELINE
%% =====================
MAIN --> CHUNK_AGENT[ChunkingAgent]
CHUNK_AGENT --> EMBED_AGENT[EmbeddingAgent]

EMBED_AGENT -->|Embeddings| OPENAI_EMBED[OpenAI Embedding API]

EMBED_AGENT --> VECTOR_AGENT[VectorStoreAgent]
VECTOR_AGENT --> QDRANT[(Qdrant Vector DB)]

%% =====================
%% CONTEXT GENERATION
%% =====================
MAIN --> CONTEXT_AGENT[ContextAgent]

CONTEXT_AGENT --> VECTOR_AGENT
CONTEXT_AGENT --> OPENAI_CHAT[OpenAI Chat Completion API]

%% =====================
%% DFMEA GENERATION
%% =====================
CONTEXT_AGENT --> DFMEA_JSON[DFMEA JSON Output]

%% =====================
%% WRITING OUTPUT
%% =====================
DFMEA_JSON --> WRITER[WriterAgent]
WRITER --> EXCEL_OUT[(Excel DFMEA Output)]
WRITER --> JSON_OUT[(Raw JSON Output)]

%% =====================
%% METADATA & FEEDBACK
%% =====================
VECTOR_AGENT --> FEEDBACK[feedback_store.py]
CONTEXT_AGENT --> FEEDBACK

%% =====================
%% APP SERVER & DB
%% =====================
FE --> APP[app.py<br/>FastAPI Server]

APP --> MONGO_CLIENT[mongodb.py]
MONGO_CLIENT --> MONGO[(MongoDB Atlas)]

%% =====================
%% LLM CLIENTS
%% =====================
OPENAI_CLIENT[openai_client.py] --> OPENAI_CHAT
OPENAI_CLIENT --> OPENAI_EMBED

AZURE_CLIENT[azure_openai_client.py<br/>(Legacy / Optional)]
AZURE_CLIENT -.-> AZURE_OPENAI[(Azure OpenAI)]

%% =====================
%% FLOW NOTES
%% =====================
MAIN -. orchestrates .-> CHUNK_AGENT
MAIN -. orchestrates .-> CONTEXT_AGENT
MAIN -. orchestrates .-> WRITER
