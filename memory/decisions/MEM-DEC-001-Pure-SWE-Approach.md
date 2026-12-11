# MEM-DEC-001: Pure SWE-1.6 Slow Approach - Manual GitHub Integration

## Decision
Use SWE-1.6 Slow as the primary LLM for all framework operations, with manual GitHub operations through GitHub's web interface. GitHub MCP integration was attempted but not feasible due to authentication limitations.

## Context
- Framework requires both complex reasoning capabilities and GitHub-specific operations
- SWE-1.6 Slow provides superior performance for framework-specific tasks
- GitHub MCP integration was attempted but device authentication was not available
- Manual GitHub operations through web interface provide a viable alternative

## Decision Rationale

### Why SWE-1.6 Slow as Primary LLM
1. **Framework Integration**: Deep integration with Devin CLI's subagent system, skills, and capabilities
2. **Complex Reasoning**: Superior performance for incident analysis, health checks, and knowledge curation
3. **Memory System**: Better integration with framework's memory and provenance systems
4. **Specialized for Software Engineering**: Optimized for the types of tasks in production support

### Why Manual GitHub Operations
1. **Authentication Limitations**: GitHub MCP requires device authentication which is not available
2. **Simplicity**: Manual GitHub operations through web interface are straightforward and reliable
3. **No Additional Dependencies**: Removes dependency on external MCP server availability
4. **Team Familiarity**: Most team members are already familiar with GitHub's web interface

### Alternatives Considered
1. **GitHub MCP Integration**: Attempted but not feasible due to authentication limitations
2. **GitHub Copilot as Primary LLM**: Rejected due to limited framework integration and loss of specialized SWE capabilities
3. **Custom GitHub Integration**: Rejected due to maintenance overhead
4. **Separate Copilot CLI Installation**: Accepted as complementary approach for quick code tasks

## Implementation Details

### Configuration
- Removed GitHub MCP server from `.devin/config.json` due to authentication limitations
- Devin CLI installed successfully (v3000.3.27)
- Framework operates with pure SWE-1.6 Slow approach

### Task Approach
- **SWE-1.6 Slow**: All framework operations including complex reasoning, framework workflows, incident analysis, knowledge curation
- **Manual GitHub**: GitHub operations performed through GitHub's web interface based on SWE-1.6 Slow analysis and recommendations

### Workflow Pattern
1. Use SWE-1.6 Slow for analysis, investigation, and recommendations
2. Implement GitHub operations manually based on AI recommendations
3. Document outcomes back into framework knowledge base

## Impact Assessment

### Positive Impacts
1. **Simplified Architecture**: No dependency on external MCP servers
2. **Maintained Framework Performance**: SWE-1.6 Slow excels at all core tasks
3. **No Authentication Complexity**: Eliminates OAuth/token management issues
4. **Reliable Operations**: Manual GitHub operations are dependable and familiar

### Potential Risks
1. **Manual Overhead**: GitHub operations require manual execution
2. **Workflow Complexity**: Need to transfer AI recommendations to manual actions
3. **Potential for Delay**: Manual steps may slow down GitHub-related workflows

### Mitigation Strategies
1. **Clear Workflow Documentation**: Documented manual GitHub workflow patterns
2. **Training**: Team training on AI-to-manual workflow transitions
3. **Templates**: GitHub issue/PR templates based on AI recommendations
4. **Monitoring**: Track manual GitHub operation efficiency

## Success Criteria
- SWE-1.6 Slow successfully handles all framework operations
- Team members trained on manual GitHub workflow approach
- Clear documentation for AI-to-manual workflow transitions
- No degradation in framework capabilities
- Documented best practices for manual GitHub operations

## Rollout Plan
1. **Phase 1**: SWE-1.6 Slow setup and documentation (Completed 2026-07-30)
2. **Phase 2**: Manual GitHub workflow documentation
3. **Phase 3**: Team training on AI-to-manual workflows
4. **Phase 4**: Optimization of manual GitHub processes

## Review Schedule
- Review effectiveness after 30 days of usage
- Quarterly review of tool usage patterns
- Annual assessment of alternative LLM/MCP options

## Related Decisions
- None currently

## Related Documentation
- [Manual GitHub Workflow Guide](../../docs/MANUAL-GITHUB-WORKFLOW.md) (to be created)
- [Framework README](../../README.md)
- [Devin CLI Models Documentation](https://docs.devin.ai/cli/models)

## Metadata
- **Decision ID**: MEM-DEC-001
- **Title**: Pure SWE-1.6 Slow Approach - Manual GitHub Integration
- **Created**: 2026-07-30
- **Last Updated**: 2026-07-30
- **Decision Maker**: Framework Governance Agent
- **Status**: Implemented
- **Keywords**: LLM, SWE-1.6, manual GitHub, workflow, AI-to-manual, framework