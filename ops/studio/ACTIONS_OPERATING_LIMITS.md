# Actions operating limits

Status: operational guidance; enforcement and account budget verification pending.

GitHub-hosted Actions is for repository-associated software development, testing, deployment and publication within GitHub terms. Do not use it as an always-on commercial media factory, general compute service or content delivery network. Bounded lesson preview renders are software integration tests, not authorization for continuous commercial rendering. Use suitable authorized external production tools or independently provisioned compute for production workloads.

## Capacity
- Hosted job maximum: 6 hours; workflow maximum: 35 days. Use shorter task-specific timeouts.
- Standard Linux rate documented as $0.006/minute; Free included compute $12/month and artifact storage 500 MB; Pro $18/month and 1 GB. Actual account plan, remaining allowance and spending controls must be verified before scaling. No incremental expenditure authorized.
- Standard GITHUB_TOKEN limit 1000 requests/hour/repository; honor secondary limits and retry guidance.
- Use event-driven execution, bounded concurrency, idempotent recovery, minimal artifact retention, least privilege, no idle polling, no quota circumvention.
- Feed verified usage into existing canonical reporting at 04:00 and 16:00 Cambodia time. Do not invent usage values or parallel ledgers.
- No public release without authorization. AssetOS remains untouched.

## Authoritative references
- https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features
- https://docs.github.com/en/actions/reference/limits
- https://docs.github.com/en/billing/concepts/product-billing/github-actions

Reviewed 2026-12-19. Recheck changing limits before capacity changes.
