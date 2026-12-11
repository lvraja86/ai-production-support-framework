---
name: local-llm
description: Use local Ollama models (qwen2.5-coder:7b) for AI tasks to reduce token usage from cloud models (SWE-1.6). Ideal for offline operations, cost-sensitive tasks, and when cloud access is limited.
---

# Local LLM Skill

## Purpose
Use local Ollama models (qwen2.5-coder:7b) for AI tasks to reduce token usage from cloud models (SWE-1.6). Ideal for offline operations, cost-sensitive tasks, and when cloud access is limited.

## When to Use
- Code generation and refactoring tasks
- Text analysis and summarization
- Documentation generation
- Code explanations
- When cloud API limits are reached
- Cost-sensitive operations
- Offline or air-gapped environments

## When NOT to Use
- Complex multi-file refactors requiring deep reasoning (use opus/gpt)
- Tasks requiring extensive context beyond local model's capabilities
- When cloud model quality is critical for the task
- Production incident response requiring highest accuracy

## Capabilities
- Text generation using ollama_generate
- Multi-turn conversations using ollama_chat
- Vector embeddings using ollama_embed
- Model management (list, pull, delete)
- Context-aware responses (32768 token context)

## Available Models
- qwen2.5-coder:7b (4.7 GB, Q4_K_M quantization)
  - Parameter size: 7.6B
  - Context length: 32768 tokens
  - Capabilities: completion, tools, insert

## Workflow
1. Check if task is suitable for local model (simple, self-contained)
2. Load relevant context from knowledge base if needed
3. Use mcp_call_tool with ollama server
4. Choose appropriate tool:
   - ollama_generate for single-prompt tasks
   - ollama_chat for multi-turn conversations
   - ollama_embed for vector operations
5. Process and format response
6. Fall back to cloud model if quality insufficient

## MCP Tools Available
- ollama_list - List available models
- ollama_show - Get model details
- ollama_generate - Single-prompt text generation
- ollama_chat - Multi-turn conversations with tool calling
- ollama_embed - Generate vector embeddings
- ollama_pull - Download new models
- ollama_delete - Remove models
- ollama_ps - List running models

## Example Usage
```bash
# Generate code
mcp_call_tool ollama ollama_generate '{"model": "qwen2.5-coder:7b", "prompt": "Write a function to parse JSON"}'

# Chat with context
mcp_call_tool ollama ollama_chat '{"model": "qwen2.5-coder:7b", "messages": [{"role": "user", "content": "Explain this code"}]}'

# Generate embeddings
mcp_call_tool ollama ollama_embed '{"model": "nomic-embed-text", "input": "text to embed"}'
```

## Model Selection Guidelines
- Use qwen2.5-coder:7b for coding tasks
- Use nomic-embed-text for embeddings (pull if needed)
- Default temperature: 0.7 for balanced creativity
- Use format: "json" for structured output

## Cost Savings
Local models reduce cloud API costs significantly:
- No per-token cloud pricing
- No rate limits
- No internet dependency
- Predictable performance

## Limitations
- Limited to models installed locally
- Single GPU (if using GPU acceleration)
- Quality may be lower than frontier cloud models
- Requires sufficient RAM/disk space

## Dependencies
- Ollama running locally (http://localhost:11434)
- MCP server configured in .devin/mcp_config.json
- Python mcp-ollama-python package installed
