# System Designs

Reference diagrams for AI agent applications. These are general patterns; we'll adapt one once we pick a project.

## 1. High-Level Architecture

The main building blocks of an agent app.

```mermaid
flowchart TB
    User([User]) --> FE[Frontend<br/>Chat / Web UI]
    FE --> API[API Layer<br/>API Gateway + Auth]
    API --> Agent[Agent Orchestrator<br/>Lambda / Container]

    Agent <--> LLM[LLM<br/>Amazon Bedrock]
    Agent <--> Memory[(Memory<br/>DynamoDB)]
    Agent <--> Tools[Tools]
    Agent <--> RAG[Retrieval / RAG]

    RAG --> VDB[(Vector Store)]
    Agent --> Logs[Logging<br/>CloudWatch]
```

## 2. The Agent Loop

How the agent reasons and acts until the task is done.

```mermaid
flowchart LR
    Start([User request]) --> Think[LLM decides<br/>next step]
    Think -->|Needs info / action| Tool[Call a tool]
    Tool --> Observe[Return result<br/>to LLM]
    Observe --> Think
    Think -->|Has answer| Done([Respond to user])
```

## 3. Request Flow (Sequence)

What happens step by step when a user sends a message.

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant L as LLM
    participant T as Tool

    U->>A: Ask a question
    A->>L: Prompt + available tools
    L-->>A: "Call tool X with input Y"
    A->>T: Run tool X(Y)
    T-->>A: Tool result
    A->>L: Prompt + tool result
    L-->>A: Final answer
    A-->>U: Response
```

## 4. RAG (Retrieval-Augmented Generation)

How the agent looks things up in our own data.

```mermaid
flowchart LR
    subgraph Ingestion
        Docs[(Documents<br/>S3)] --> Chunk[Split into chunks]
        Chunk --> Embed1[Create embeddings]
        Embed1 --> VDB[(Vector Store)]
    end

    subgraph Query
        Q([User question]) --> Embed2[Embed question]
        Embed2 --> Search[Find similar chunks]
        VDB --> Search
        Search --> LLM[LLM answers<br/>using chunks]
        LLM --> Ans([Answer])
    end
```

## 5. Multi-Agent (Optional, More Advanced)

One supervisor agent delegates to specialized agents.

```mermaid
flowchart TB
    User([User]) --> Sup[Supervisor Agent]
    Sup --> R[Research Agent]
    Sup --> D[Data Agent]
    Sup --> W[Writer Agent]
    R --> Sup
    D --> Sup
    W --> Sup
    Sup --> Out([Final response])
```
