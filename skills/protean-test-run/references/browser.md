# Browser observations

- Identify affected routes, entry points, roles, and viewport needs from the request or change. Prefer an existing journey when it covers the risk. Use an available browser driver, agent browser tool, or approved MCP connection for direct observation.
- Confirm the intended origin and isolated profile. Use authorized test data and accounts. Check before starting a server, submitting a form, sending messages, or changing persistent state. Do not repurpose a personal session.
- Establish a known initial state. Act through user-visible controls, wait for a meaningful state change, then inspect the resulting page, navigation, focus, or saved state. Check a relevant negative path and viewport when in scope.
- Capture the route, viewport, action, expected and actual result. Use console or network observations as supporting evidence, not substitutes for the visible outcome. Save redacted screenshots or traces only when authorized.
- Clean up only owned resources within scope. A successful build, request, or static page inspection cannot establish that a click worked. Report unavailable browser coverage explicitly.
