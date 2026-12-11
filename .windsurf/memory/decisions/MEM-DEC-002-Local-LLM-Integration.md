# Decision: Local LLM Integration via Ollama

## Decision ID
MEM-DEC-002

## Date
2026-10-09

## Decision
Integrate Ollama MCP server with qwen2.5-coder:7b model to provide local LLM inference capabilities for cost-sensitive tasks.

## Context
- Framework currently uses SWE-1.6 Slow (cloud model) for all AI operations
- Cloud token usage can be expensive for frequent operations
- User requested integration of local Ollama model to reduce costs
- Ollama 0.35.0 is installed with qwen2.5-coder:7b (4.7 GB) available
- MCP (Model Context Protocol) provides standardized integration

## Alternatives Considered
1. **Continue cloud-only approach**: Higher costs, no offline capability
2. **Use different local model**: qwen2.5-coder:7b selected for good code generation and reasonable size
3. **Multiple MCP servers**: Python version selected for simplicity and Windsurf compatibility

## Decision Rationale
- **Cost savings**: Local models eliminate per-token cloud pricing
- **Offline capability**: Works without internet access
- **No rate limits**: Unlimited local inference
- **Hybrid approach**: Use local for simple tasks, cloud for complex reasoning
- **Model quality**: qwen2.5-coder:7b provides good code generation (7.6B parameters, 32768 context)
- **MCP standard**: Enables integration with multiple AI clients (Windsurf, Devin CLI, etc.)

## Implementation
- Installed mcp-ollama-python package (already present)
- Configured MCP server in .devin/mcp_config.json
- Created local-llm skill for framework usage
- Updated README.md and .windsurfrules with integration details
- Tested connection and model inference successfully

## Usage Guidelines
**Use local model for:**
- Code generation and refactoring
- Text analysis and summarization
- Documentation generation
- Cost-sensitive operations
- Offline environments

**Use cloud model (SWE-1.6 Slow) for:**
- Complex multi-file refactors
- Tasks requiring deep reasoning
- Production incident response
- When highest accuracy is critical

## Impact
- Reduced cloud token usage for simple tasks
- Added offline capability
- Maintained quality for complex tasks via hybrid approach
- Minimal overhead (4.7 GB disk space for model)

## Monitoring
- Track token usage reduction
- Monitor quality of local model outputs
- Evaluate cost savings over time
- Consider adding more models if needed

## Related Artifacts
- .devin/mcp_config.json
- .windsurf/skills/local-llm.md
- README.md (AI Configuration section)
- .windsurfrules (updated capabilities)
- provenance/PROVENANCE-LEDGER.md

## Review Date
2026-11-09 (1 month review)
