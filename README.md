# alert-to-pr-demo

A small orders API with **a deliberate bug**. It's the target for experiments
where a production alert leads a coding agent to open a pull request.

The repo doesn't depend on how the agent runs, so different setups can work on
the same bug and be compared.

## Experiments

Each experiment opens its pull requests against its own branch. `main` keeps the
bug, so every experiment starts from the same code, tagged `baseline`.

| Branch | Agent runs in |
|---|---|
| `experiment/openshell` | OpenShell sandbox on GKE |
| `experiment/substrate` | Agent Substrate (gVisor) on GKE |

Start another one:

```bash
git push origin 'baseline^{commit}:refs/heads/experiment/<name>'
```

To repeat an experiment, use a new branch such as `experiment/openshell-2`. That
keeps the earlier pull requests and results intact.

## Run it

```bash
python3 -m orders.server                       # listens on :8080
curl localhost:8080/orders/1001/total          # {"order": "1001", "total": 4500}
python3 -m pytest -q
```

The tests pass even though the bug is there: they don't cover it. Errors are
logged to stdout as JSON with a `severity`, a stack trace and
`"event": "request_failed"`, which Cloud Logging can turn into an alert.

`deploy/orders-api.yaml` runs it on Kubernetes.

Not for production use: there is no authentication and the data is made up.
