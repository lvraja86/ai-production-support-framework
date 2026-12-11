# Capacity Planning Prompt

## Purpose
Assess team capacity and resource needs for production support operations.

## When to Use
- Quarterly capacity planning
- When adding new applications to support scope
- During hiring or resource allocation discussions

## Prompt Template

I need to assess the production support team's capacity.

**Current State:**
- **Team Size**: [Number of engineers]
- **Applications Supported**: [Number and complexity]
- **Shift Coverage**: [Coverage model]
- **Current Workload**: [Incidents per week, alerts per day, etc]

**Growth Factors:**
- **New Applications**: [Apps being added in next quarter]
- **Volume Trends**: [Increasing/decreasing/stable]
- **Complexity Changes**: [Systems becoming more/less complex]
- **Strategic Initiatives**: [New projects requiring support]

Please provide a capacity analysis including:

1. **Current Utilization** - Team utilization percentage
2. **Workload Breakdown** - Time spent on reactive vs proactive work
3. **Bottleneck Analysis** - Where capacity is constrained
4. **Growth Impact** - How new apps/initiatives will affect capacity
5. **Resource Recommendations** - Additional headcount or automation needed
6. **Efficiency Opportunities** - Where automation can reduce workload
7. **Risk Assessment** - Risks of current capacity levels
8. **Scenarios** - Best case, expected case, worst case projections

## Expected Output
Comprehensive capacity analysis with specific recommendations and projections.

## Dependencies
- progress/OPERATIONAL-DASHBOARD.md for workload metrics
- memory/patterns/ for seasonal trends
- memory/decisions/ for strategic context
