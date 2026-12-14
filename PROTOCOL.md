# Research protocol v1

The inputs are a declared image-quality record and, when present, a structured prediction response from a research classifier. Disposition identifiers link the report trace to the corresponding rule below. This protocol defines portfolio-demo behavior.

## image_unusable

With failed, absent, or unrecognized quality evidence, skip the prediction tool and record the quality outcome.

## model_unavailable

With passing quality evidence and an absent or invalid prediction response, record that a valid model signal could not be retrieved.

## model_deferred

With a valid response that explicitly defers, record the model's deferral.

## signal_detected

With a valid response that did not defer and a score at or above the model's benchmark cut-off, record the model signal.

## signal_below_threshold

With a valid response that did not defer and a score below the model's benchmark cut-off, record that the model score fell below that cut-off.
