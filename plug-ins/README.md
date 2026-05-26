# Release & Deployment Command Center - Plug-ins Directory

This directory contains adapter templates and implementations for integrating external data sources with the Release Command Center.

## Adapter Architecture

Each adapter implements a standardized interface to:
1. **Authenticate** with external services
2. **Fetch** deployment data
3. **Map** external formats to the unified `DeploymentPlan` schema

This ensures a plug-and-play architecture where any upstream data feed (Jira, ServiceNow, GitHub, etc.) can seamlessly integrate with the core orchestrator.

## Included Templates

- **JiraAdapter** - Enterprise issue tracking
- **ServiceNowAdapter** - Change management and CMDB
- **GitHubActionsAdapter** - CI/CD workflow tracking

## Development

To create a new adapter:

1. Inherit from `AdapterInterface` in `adapter_template.py`
2. Implement the three core methods
3. Test mapping to the unified schema
4. Register in the backend's adapter registry

## Data Contract

All adapters must output data conforming to the unified JSON schema defined in:
`backend/app/schemas/deployment.py`

This ensures the frontend dashboard receives consistent, standardized data regardless of source.
