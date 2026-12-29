# Security Policy

## Supported versions

This is a research and simulation project. Security fixes, if needed, are applied to the latest version on the main branch.

| Version | Supported |
| --- | --- |
| main (latest) | Yes |
| Older commits | No |

## Reporting a vulnerability

Please do not open a public issue for security vulnerabilities.

Instead, report them privately to the maintainer through GitHub: use the repository's private vulnerability reporting feature if it is enabled (Security tab), or contact @Liyao09 directly.

Include:

- A description of the vulnerability and its impact.
- Steps to reproduce, including environment (WSL2, Ubuntu, ROS 2 distribution) and launch commands.
- Any relevant logs, with secrets, tokens, and personal information removed.

## Scope notes

- This project runs in simulation (Gazebo) and is not intended for safety-critical or production robot deployment without additional review.
- Never commit credentials, tokens, or personal data to this repository. If you find any committed secret, report it privately as above so it can be revoked and removed.
