---
name: model-selection-demo
description: Demonstrates practical implementation of selective model usage between local qwen2.5-coder:7b and cloud SWE-1.6.
---

# Model Selection Demo

## Purpose
Demonstrates practical implementation of selective model usage between local qwen2.5-coder:7b and cloud SWE-1.6.

## Demo Scenario: Health Check Report Generation

### Task: Generate SOD Health Check Report

**Task Classification:**
- Complexity: Simple (Tier 1)
- Criticality: Low
- Context Size: < 10K tokens
- Production Impact: None
- **Selected Model: Local qwen2.5-coder:7b**

### Implementation

#### Step 1: Use Local Model (via MCP)

```python
# Call local-llm skill
mcp_call_tool(
    server_name="ollama",
    tool_name="ollama_generate",
    arguments={
        "model": "qwen2.5-coder:7b",
        "prompt": "Generate a health check report based on the following data: [health check data]",
        "options": {
            "temperature": 0.7,
            "num_predict": 1000
        },
        "format": "json"
    }
)
```

**Benefits:**
- Cost: $0 (local inference)
- Speed: Fast (no network latency)
- Privacy: Data stays local
- Offline: Works without internet

---

## Demo Scenario: Incident Triage

### Task: Triage P2 Incident with Application Impact

**Task Classification:**
- Complexity: Moderate (Tier 2)
- Criticality: Medium
- Context Size: ~15K tokens
- Production Impact: Medium
- **Selected Model: Cloud SWE-1.6**

### Implementation

#### Step 1: Use Cloud Model (SWE-1.6)

This is handled automatically by the system - you just perform the task normally using your available tools (read, grep, code_search, etc.).

**Benefits:**
- Quality: Higher accuracy for critical analysis
- Context: Can handle larger context windows
- Reasoning: Better at complex decision-making
- Tools: Better tool coordination

---

## Hybrid Approach: Complex Report with Simple Parts

### Task: Generate Post-Incident Review Report

**Strategy:** Split task into components

#### Component 1: Log Analysis (Cloud - Tier 2)
```python
# Use SWE-1.6 for complex log analysis
code_search(search_term="Analyze error patterns in logs")
```

#### Component 2: Timeline Generation (Local - Tier 1)
```python
# Use local model for simple timeline formatting
mcp_call_tool(
    server_name="ollama",
    tool_name="ollama_generate",
    arguments={
        "model": "qwen2.5-coder:7b",
        "prompt": "Format these events into a timeline: [event data]"
    }
)
```

#### Component 3: Root Cause Analysis (Cloud - Tier 3)
```python
# Use SWE-1.6 for deep reasoning
# (handled by system)
```

#### Component 4: Report Formatting (Local - Tier 1)
```python
# Use local model for final formatting
mcp_call_tool(
    server_name="ollama",
    tool_name="ollama_generate",
    arguments={
        "model": "qwen2.5-coder:7b",
        "prompt": "Format this content into a markdown report: [report content]"
    }
)
```

**Total Cost Savings:** ~60% (2 of 4 components on local model)

---

## Implementation Pattern in Skills

### Pattern 1: Local-First with Fallback

```python
def generate_documentation(content):
    # Try local first
    try:
        result = mcp_call_tool(
            server_name="ollama",
            tool_name="ollama_generate",
            arguments={
                "model": "qwen2.5-coder:7b",
                "prompt": f"Generate documentation for: {content}"
            }
        )
        # Check quality
        if quality_check(result):
            return result
    except Exception as e:
        log_error("Local model failed: {e}")

    # Fallback to cloud
    return generate_with_cloud_model(content)
```

### Pattern 2: Explicit Model Selection

```python
def process_task(task_info):
    model = select_model(task_info)

    if model == "local":
        return process_with_local_model(task_info)
    else:
        return process_with_cloud_model(task_info)
```

### Pattern 3: Cost-Optimized Batch Processing

```python
def process_batch(items):
    # Categorize items
    simple_items = [i for i in items if is_simple(i)]
    complex_items = [i for i in items if is_complex(i)]

    # Process simple items in parallel on local model
    simple_results = [process_with_local(i) for i in simple_items]

    # Process complex items on cloud model
    complex_results = [process_with_cloud(i) for i in complex_items]

    return simple_results + complex_results
```

---

## Testing the Implementation

### Test 1: Simple Code Generation (Local)

```bash
# Generate a simple function
mcp_call_tool ollama ollama_generate '{
  "model": "qwen2.5-coder:7b",
  "prompt": "Write a Python function to parse JSON from a string"
}'
```

### Test 2: Complex Analysis (Cloud)

```bash
# This uses SWE-1.6 automatically
code_search(search_term="Analyze cross-system dependencies in authentication flow")
```

### Test 3: Hybrid Workflow

```bash
# 1. Extract data with local model
mcp_call_tool ollama ollama_generate '{
  "model": "qwen2.5-coder:7b",
  "prompt": "Extract error codes from this log file"
}'

# 2. Analyze patterns with cloud model
code_search(search_term="Analyze error patterns and root causes")

# 3. Format report with local model
mcp_call_tool ollama ollama_generate '{
  "model": "qwen2.5-coder:7b",
  "prompt": "Format this analysis into a report"
}'
```

---

## Monitoring and Optimization

### Track Model Usage

Create `memory/cost-tracking/model-usage.md`:

```markdown
# Model Usage Tracking

## 2026-10-13
- Local model tasks: 15
- Cloud model tasks: 8
- Estimated cost savings: $12.50
- Quality issues: 0
```

### Optimize Thresholds

Based on experience:
- If local model quality < 80%, move task to Tier 2
- If cloud cost > threshold, consider simplifying task
- Adjust complexity categories based on real performance

---

## Quick Reference

| Task Type | Model | MCP Tool | Notes |
|-----------|-------|----------|-------|
| Simple code gen | Local | ollama_generate | Tier 1 |
| Documentation | Local | ollama_generate | Tier 1 |
| Health reports | Local | ollama_generate | Tier 1 |
| Incident triage | Cloud | N/A (auto) | Tier 2 |
| Multi-file refactor | Cloud | N/A (auto) | Tier 2 |
| Production incident | Cloud | N/A (auto) | Tier 3 |
| Architectural decision | Cloud | N/A (auto) | Tier 3 |

---

## Next Steps

1. Implement model-selector skill in master orchestrator
2. Add cost tracking to memory system
3. Monitor quality of local model outputs
4. Adjust thresholds based on experience
5. Document best practices in memory/
