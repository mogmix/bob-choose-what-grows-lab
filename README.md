# Turn a Bob rule into a Git gate

Use [IBM Bob](https://bob.ibm.com/) to enforce one rule: SEPA parsing must stay independent of account state. The app runs in memory with synthetic data.

## Before the session

You need Bash, Git, [uv](https://docs.astral.sh/uv/getting-started/installation/) ≥ 0.13, [prek](https://prek.j178.dev/installation/) ≥ 0.5.5, and internet access for setup.

```sh
git clone https://github.com/mogmix/bob-choose-what-grows-lab.git
cd bob-choose-what-grows-lab
./bootstrap.sh
prek run -a
```

All checks should pass. Open the clone in IBM Bob and sign in. No Premium package required.

## 1 · See what the existing checks miss

```sh
git apply patches/01-candidate.patch
prek run -a
```

Only Ruff fails: it flags the unused `hashlib` import. In `src/banking_lab/sepa.py`, remove `hashlib` and the blank line below it. Rerun the checks: all pass even though the parser still imports `banking`.

## 2 · Ask Bob to write the missing check

Give Bob the [prompt](docs/PROMPT.md). The [workspace rules](.bob/rules/checks.md) guide the implementation. See [custom rules](https://bob.ibm.com/docs/ide/configuration/rules) for how Bob loads them.

Review the script and tests: the XML parser import should pass; the `banking` import should fail. Run `prek run -a`: **only the new check should fail**, naming the forbidden import.

## 3 · Watch Git enforce the rule

```sh
git add src/banking_lab/sepa.py checks/ tests/ prek.toml
git commit -m "Add SEPA boundary check"
```

**Expect:** Git refuses the commit. Match the reported hook ID to `prek.toml` and verify that `HEAD` is unchanged.

Remove `debtor_name`, the `banking` import, and the blank line above that import. Stage the fix and retry:

```sh
git add src/banking_lab/sepa.py
git commit -m "Add SEPA boundary check"
```

**Expect:** the commit succeeds. This hook gates local commits, not merges.

## After the guided lab

Pick a [challenge](docs/CHALLENGES.md), such as trying [Bob lifecycle hooks](https://bob.ibm.com/docs/ide/configuration/lifecycle-hooks).
