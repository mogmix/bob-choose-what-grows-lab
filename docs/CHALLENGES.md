# Ideas for the unguided hour

Pick one challenge and work in a fresh clone of the starter, or make a scratch branch from your completed lab. Use Bob to draft a small change or a check. Review the diff and try a case that should pass and one that should fail. Decide whether the finding should **report** or **stop a commit**, and why. None of these challenges requires Bob Premium or adds a tool to the guided lab.

| Try | Starting point and prompt for Bob | What to look for |
| --- | --- | --- |
| **Bob Hooks: Report after a write** | Add a workspace [`PostToolUse` hook](https://bob.ibm.com/docs/ide/configuration/lifecycle-hooks) that runs `git status --short` after Bob writes a file. Ask Bob to create a scratch file, then read it. | The hook reports after the write, not the read. Compare this feedback in Bob with the Git hook that blocks a commit. |
| **Gitleaks: Catch a secret** | Ask Bob to help set up a redacted directory scan against a Gitleaks test fixture or a made-up marker with a custom rule. Use two synthetic files: one with the marker and one without. Never use real credentials or commit the fixture. | Only the intended specimen is flagged. Decide whether to block it at commit or report it elsewhere. |
| **ty: Handle a missing message ID** | Ask Bob to add a scratch helper that uppercases the result of `parse_sepa_message_id`. Run `uvx ty check src`. Ask Bob to explain what happens when an otherwise valid message has no ID. | The type checker flags the possible `None` even if the test with an ID passes. Choose the intended missing-ID behaviour and add a regression test. |
| **Vulture: Review unused code** | Run `uvx vulture src tests`. If it finds nothing, ask Bob to add an unused helper on your scratch branch. Compare it with a helper that a test calls. | Treat each finding as a lead. Ask Bob to verify usage before removing anything; rerun the checks after any removal. |
| **`uv audit`: Review dependencies** | Run `uv audit --locked --preview-features audit-command` on the clean starter. Ask Bob to help interpret the result and decide what to do if the advisory service is unreachable. | Distinguish no known findings from a scan that did not run. Could a new advisory affect a commit that changes no dependencies? |
| **Whole cents: Test a money rule** | Ask Bob to accept `Decimal("10.25")` as `1025` cents and reject `Decimal("10.251")` rather than rounding. | Show both outcomes with tests. A source check alone can’t prove correct conversion. |
| **XML: Protect a parser rule** | Ask Bob to add a regression test for the parser’s existing rejection of DTDs, using only local synthetic XML. | An ordinary message still parses, and a message with a DTD is rejected without fetching anything. |

Other project rules to try: flag new network or database client imports (an import rule is not a sandbox), accept only the supplied sample IBANs, or centralise balance writes and test that a rejected transfer leaves both balances unchanged.
