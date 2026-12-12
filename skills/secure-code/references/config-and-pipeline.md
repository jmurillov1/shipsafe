# Configuration, pipeline and containers

Read for Dockerfiles, CI workflows, infrastructure as code, environment settings and deployment files. Report findings in the usual format.

## Defaults and environments

- The default must be the safe one. If the environment variable is unset or unknown, behave as production. A debug or "local" mode is never the fallback (`v5.0.0-13.4.2`).
- Local-only features (dev mailboxes, demo endpoints, seed data, test code) must not exist in production builds (`v5.0.0-15.2.3`). Turning them on should need more than one string comparison, for example also a loopback host check.
- No default credentials or sample accounts (`v5.0.0-13.2.3`). Do not deploy source control folders such as `.git` (`v5.0.0-13.4.1`).
- No directory listings, debug endpoints, API documentation or monitoring endpoints exposed unless intended (`v5.0.0-13.4.3`, `v5.0.0-13.4.5`).

## Secrets

- Keep them out of the repository, images, build logs and echoed CI variables. Use the platform's secret store (`v5.0.0-13.3.1`) with least-privilege access (`v5.0.0-13.3.2`). Ignore env files in version control.
- Rotation follows the documented schedule (`v5.0.0-13.1.4` and `v5.0.0-13.3.4`, level 3).
- A secret that was committed is compromised: recommend rotating it, not only removing it.

## CI/CD

No ASVS requirement covers these directly; they come from the supply chain row of [risk categories](risk-categories.md).

- Pin third-party actions and images to a full commit hash or digest, not a moving tag.
- Give the workflow token the least permissions, for example read-only contents, and raise them per job.
- Never put untrusted input (pull request title, branch name, issue text) inside a shell command; pass it through an environment variable.
- Be careful with triggers that run with write access or secrets on code from forks (for example `pull_request_target`); do not check out and run the pull request's code there.
- Builds do not download and run scripts without verifying them.

## Containers

- Run as a non-root user. Pin the base image by digest, not `latest`.
- Do not copy `.env` files or keys into the image. Use multi-stage builds so build tools and secrets stay out of the final image.
- Expose only the ports that are needed.

## Infrastructure as code and cloud

- Storage is private by default, with no public ACLs unless the data is meant to be public. Encrypt in transit and at rest.
- Roles have the least privilege: no wildcard actions or resources (`v5.0.0-13.2.2`). No administration ports open to the internet.
- Separate environments, with separate credentials for each.
