# Banking behaviour to preserve

- Represent euro amounts as `Decimal` constructed from strings, never floats. Do not silently round input amounts.
- Validate both accounts, a positive finite amount, the sender's available funds, and the configured limit before changing balances. Sender and recipient must differ. A successful transfer debits and credits the same amount; a rejected transfer changes neither balance. Despite its name, `daily_limit_eur` caps each transfer; the app does not track daily totals.
- Keep SEPA parsing independent of account state. Use `defusedxml` with DTDs and external entities disabled. The parser extracts a message ID or returns `None` when it is absent; it does not validate a payment or initiate a transfer.
- Library code must not print to stdout. Do not log raw SEPA XML or account identifiers.
