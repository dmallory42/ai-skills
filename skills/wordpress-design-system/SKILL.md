---
name: wordpress-design-system
description: Consult WordPress component documentation and design tokens when selecting or implementing WordPress UI, checking component props, imports, examples, or accessibility guidance.
---

Use the configured wordpress-design-system MCP server for current component guidance. First inspect the repository's installed package versions, wrappers and nearby UI patterns.

- Discover the server's available tools rather than assuming a host-specific prefix. Codex exposes MCP tools directly; Pi uses its MCP proxy. Use the actual schema supplied by the current host.
- When the component is known, call get_component_details directly. Batch related names when its schema supports an array, up to the server's limit. Use get_components for discovery.
- Fetch get_design_tokens when choosing visual styles, not for unrelated component API questions.
- Preserve existing WordPress/WooCommerce wrappers and design conventions. Check returned APIs against installed types/source; current upstream documentation can be newer than local packages.
- For Figma handoffs, obtain layout context from the configured Figma tools, then map it to supported components. Do not infer an implementation component solely from a Figma layer name.
- If the MCP is unavailable, use installed source/types and official WordPress documentation and state the limitation. Do not invent props or require an unrelated integration setup before continuing useful local work.

Report relevant components checked and any version mismatch. This server is experimental; inspect its current schemas when a call fails.
