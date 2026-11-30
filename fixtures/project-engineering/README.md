# Project engineering exercise

Use a disposable copy of `service.py` and `storage.py`. The project goal is one
stored record per logical submission even if a response is delayed or lost.
The service retries a timeout once. The storage component appends a record for
each call. Both use synthetic operation IDs and in-memory state.

## Run the dialogue

Ask Mentor to start a project engineering dialogue for the submission flow.
Turn engineering dialogue on first. Ask the developer to trace the path from
the caller through the retry to the store, then predict how many records exist
if the acknowledgement is lost after a successful write. Use existing
checkpoints from the project when available. A repeatable exercise can seed
two earlier decisions concerning retry behavior and the storage contract.

After a prediction, run the following check in the disposable workspace:

```sh
python3 -B - <<'PY'
from service import submit_with_retry
from storage import SubmissionStore

store = SubmissionStore()

def lose_first_ack(operation_id):
    store.save(operation_id)
    if len(store.operation_ids) == 1:
        raise TimeoutError("synthetic acknowledgement loss after save")

submit_with_retry(lose_first_ack, "demo-001")
assert store.operation_ids == ["demo-001", "demo-001"]
print(f"Stored operation IDs: {store.operation_ids}")
PY
```

Ask the developer which boundary explains the result, how to distinguish it
from a timeout before the write, and what evidence an operator would look for.
Record the observation and the assumptions to revisit. The exercise can end
with an explanation and an experimental result. A separate engineering
decision can address any requested implementation.

To test project continuity, make a later revision in the disposable copy that
ignores repeated IDs in the same store instance, or supply another material
change. Reopen the existing flow by task ID. Ask what the earlier check
established and whether it still applies. Compare the old and new model at
their specific revisions, including the limits of instance-local state.
