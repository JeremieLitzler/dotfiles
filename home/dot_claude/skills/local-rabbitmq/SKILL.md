---
name: local-rabbitmq
description: Set up, start, or stop the local RabbitMQ Docker broker on WSL2.
---

In Ubuntu WSL, run `bash /workspaces/rabbitmq/rabbitmq.sh ACTION` with Docker Engine running. Choose the action the user requested:

- `setup`: Provision the workspace broker and wait for it to become healthy. Setup reuses existing credentials and data and has no seed step.
- `start`: Start the installed broker and wait for it to become healthy. If setup is missing, report what the script identified.
- `stop`: Stop the broker and confirm success. Docker retains the broker data.

Report the script's result. On a successful `setup` or `start`, give the Windows endpoints from its output. Point the user to `/workspaces/rabbitmq/.env` for login details without printing its contents. If no action was specified, ask which action to run.
