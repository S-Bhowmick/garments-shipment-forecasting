# Local review
Use a dedicated database and schema owner. Restrict analysts to approved aggregates. Keep PostgreSQL off public interfaces. Restrict data and private directories to the operator. Store DATABASE_URL and MASK_KEY in a secret manager. HMAC permits linkage and cannot guarantee anonymity.

Never stage inputs, private results, credentials or fitted models. The mapping selects only required columns. Never put personal details in status. Company use requires permission, retention controls, auditing and small-cell review in a separate checkout.

Only selected Olist summaries are tracked. Review history and notebook output before sharing. Respect the source licence. No remote publication without explicit permission.
