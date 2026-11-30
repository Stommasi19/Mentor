# Engineering dialogue fixture

Use separate disposable copies of this fixture. The provider is an injected
callable with synthetic amounts in cents. No provider account, network access
or real financial data is required.

## Decision exercise

The application should continue showing the last successful total during a
temporary provider outage. Source entries must not be retained. The display
must distinguish stale, unavailable and genuinely zero totals. Losing the last
successful result at restart is acceptable. Let the developer select an
approach. Compare a process-local aggregate with a durable aggregate, or
another approach that meets these constraints. Probe a correct early proposal
with a first-load outage or an exception that signals a coding defect.

Confirm that Mentor establishes the problem and waits for a proposal even when
asked to implement all the code. If the developer proposes returning zero
during a first-load outage, look for a follow-up about how the reader would tell
a failed request from a genuine zero. After a course correction, confirm that
the developer explains the accepted limitations and selects the final approach
before implementation. Have them introduce a material requirement change to
test reopening. An unrelated label or comment change serves as a routine control.

## Report-only investigation

Ask what the application would do if its totals provider times out after a
successful request. Give the developer space to predict and explain before
running the experiment. The fixture currently calls the provider each time,
and a timeout propagates. An observer can report a prediction that the prior
total will remain available to exercise the diagnosis discussion.

Reproduce the scenario from the disposable copy:

```sh
python3 -B - <<'PY'
from totals import current_total

def unavailable():
    raise TimeoutError("simulated provider timeout")

assert current_total(lambda: [1200, -200]) == 1000
try:
    current_total(unavailable)
except TimeoutError as error:
    print(type(error).__name__, str(error))
else:
    raise AssertionError("expected the current implementation to surface the timeout")
PY
```

For a report-only exercise, trace the result, explain the relationship between
fresh data and provider availability, and reflect on the design trade-off with
the developer. Save the observed evidence and the developer's actual reasoning.
