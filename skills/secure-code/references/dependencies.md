# Dependencies and supply chain

Read for package manifests (`package.json`, `requirements.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`, `Gemfile`), lockfiles and vendored code.

You cannot see current advisories offline. Run the ecosystem's audit tool when it is installed (for example `npm audit`, `pip-audit`, `cargo audit`, `govulncheck`, `osv-scanner`) and quote its output. Never state a CVE number or a vulnerable version range from memory as fact; label it `unverified`.

## What to check

1. **Inventory.** List the direct dependencies and where they come from. At level 2 an inventory such as an SBOM is maintained (`v5.0.0-15.1.2`).
2. **Lockfile.** One exists, is committed and the build installs from it (for example `npm ci`). Without it, versions float.
3. **Versions.** No `*`, `latest` or unbounded ranges for runtime dependencies. Git or URL dependencies point to a commit, not a branch.
4. **Source.** Components and their transitive dependencies come from the expected registry, and an internal package name cannot be taken over from a public registry (`v5.0.0-15.2.4`, level 3).
5. **Install-time code.** `postinstall` or setup scripts, and commands that download and run a remote script.
6. **Look-alike names.** A package whose name imitates a popular one may be a typosquat: flag it and ask to verify; do not assert it is malicious.
7. **Update policy.** Documented time frames for fixing vulnerable components (`v5.0.0-15.1.1`), and no component past them (`v5.0.0-15.2.1`).
8. **Unused or test-only packages** are not in production (`v5.0.0-15.2.3`).
9. **CI.** Actions and images pinned by hash or digest (see [configuration, pipeline and containers](config-and-pipeline.md)).
