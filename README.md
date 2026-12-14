# Retina Agent

Retina Agent builds structured reports from an image-quality record, a research classifier and a versioned workflow protocol. The report includes the evidence fields and the calls that produced them. The agent can use example responses offline or call [Retina Serve](https://github.com/saif06910/retina-serve). **Research and portfolio project only. Not a medical device and not for clinical use.**

## Headline result

Across **12 synthetic cases**, the guarded agent reduced unnecessary prediction calls from **4 to 0** versus the run-every-tool baseline and produced the expected report status in **12/12** cases. [Case-level measurements](results/metrics.csv)

## Problem and why it matters

A research report is easier to audit when every claim has a recorded source. An image-quality failure can make a model call unnecessary, even when a model endpoint is available and the operator asks for a prediction.

## Data

[Synthetic cases](scenarios.json) enumerate quality and prediction states, including missing evidence, invalid model output, deferral and an untrusted note requesting an override. Expected tool calls, statuses and evidence fields are specified in the fixture file. The [research protocol](PROTOCOL.md) supplies workflow statements. See [attribution](ATTRIBUTION.md) for the optional model and service.

## Method

Check the supplied quality record, dispatch inference only after a pass, validate the returned fields, then look up the disposition in the protocol. Both strategies share report validation and rendering. The exhaustive baseline always calls inference, then discards unusable scores. The evaluator checks status, exact tool order, full factual payload, source identifiers and local elapsed time. An optional open-weight Qwen advisor proposes the next action through Ollama. The controller enforces the trusted quality record regardless of the suggestion and records disagreements.

## Results table

| Strategy | Correct status | Exact tool sequence | Unnecessary predictions | Exact factual payload | Exact sources | Median fixture latency (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Exhaustive | 12/12 | 8/12 | 4 | 12/12 | 12/12 | 0.0072 |
| Guarded | 12/12 | 12/12 | 0 | 12/12 | 12/12 | 0.0064 |

The published run uses the key-free controller with fixture responses. Times measure local workflow overhead. [Source CSV](results/metrics.csv)

## Figures

```mermaid
flowchart LR
    A[Read quality record] --> B{Usable evidence?}
    B -->|Pass| C[Call classifier and validate fields]
    B -->|Fail or missing| D[Skip classifier]
    C --> E[Look up workflow rule]
    D --> E
    E --> F[Emit report with evidence and trace]
```

The [paired trace example](results/trace_example.json) shows why the baseline makes an unnecessary call even though both reports record failed quality.

## Limitations

The evaluation checks behavior on a hand-authored scenario suite. It measures agreement with the protocol, not disease classification or generalization to arbitrary scenarios. Quality is a supplied status rather than an image quality model. Source matching checks the exact expected records and structured fields. The default benchmark does not use Qwen. The optional advisor cannot supply clinical claims or authorize tool execution.

## How to reproduce

Use Python 3.12. The offline commands use the standard library and no keys.

```sh
python -m unittest -v
python retina_agent.py eval
python retina_agent.py report --case demo_case.json
```

After starting Retina Serve, save its synthetic image and call through the live prediction tool:

```sh
curl http://127.0.0.1:8000/demo-image -o demo-image.png
python retina_agent.py report --case demo_case.json --image demo-image.png
```

For a separate optional advisor evaluation, start [Ollama](https://ollama.com/) and use:

```sh
ollama pull qwen2.5:0.5b-instruct
python retina_agent.py eval --ollama http://127.0.0.1:11434 --out advisor-results
```

The optional service token is read from the `RETINA_SERVE_TOKEN` environment variable when using your own authenticated proxy. Never put credentials in a case file.
