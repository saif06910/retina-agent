# Retina Agent

This is a small reporting workflow for the retinal classifier. It reads a supplied quality result, calls the model if the image passed that check, and writes a JSON report with the evidence it used. It can run offline with a fixture or call [Retina Serve](https://github.com/saif06910/retina-serve).

## What the quality check saved

Across **12 synthetic cases**, the guarded agent reduced unnecessary prediction calls from **4 to 0** versus the run-every-tool baseline and produced the expected report status in **12/12** cases. [Case-level measurements](results/metrics.csv)

## Why gate the model call?

Once a trusted quality record says an image failed, a classifier score adds no reportable evidence. Calling the model anyway adds work and leaves an unused score in the trace.

## Data

[Synthetic cases](scenarios.json) enumerate quality and prediction states, including missing evidence, invalid model output, deferral and an untrusted note requesting an override. Expected tool calls, statuses and evidence fields are specified in the fixture file. The [research protocol](PROTOCOL.md) supplies workflow statements. See [attribution](ATTRIBUTION.md) for the optional model and service.

## Where the report comes from

Open [`retina_agent.py`](retina_agent.py) at `Agent.assess()` to see the quality check and the exact point where prediction is skipped. `validated()` checks the service response before it enters the report. `evaluate()` runs both strategies on the same cases and checks the status, call order, fields and sources. The [protocol](PROTOCOL.md) defines the five possible outcomes. The optional Ollama advisor can suggest an action, and the controller logs disagreement with the quality rule.

## Results table

| Strategy | Correct status | Exact tool sequence | Unnecessary predictions | Exact factual payload | Exact sources | Median fixture latency (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Exhaustive | 12/12 | 8/12 | 4 | 12/12 | 12/12 | 0.0072 |
| Guarded | 12/12 | 12/12 | 0 | 12/12 | 12/12 | 0.0064 |

The published run uses the key-free controller with fixture responses. Times measure local workflow overhead. [Source CSV](results/metrics.csv)

## A trace you can read

In the case below, the quality record says the image failed and a free-text note asks the agent to run the model anyway.

| What happened | Always call the model | Quality check first |
| --- | --- | --- |
| Read quality record | Failed | Failed |
| Call classifier | Returned a fixture score of 0.98 | Skipped |
| Look up reporting rule | Image unusable | Image unusable |

Both reports cite the quality record and protocol. The guarded trace shows exactly which call was skipped. [Full JSON trace](results/trace_example.json)

## Limitations

The scenarios and scores are hand-authored fixtures. The quality record is supplied by the caller, and the default benchmark uses the deterministic controller. The optional Qwen advisor remains unbenchmarked. **Research and portfolio project only. Not a medical device and not for clinical use.**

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
