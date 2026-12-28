# Learning LangGraph

I built a two-node graph to see how LangGraph keeps track of a value and decides when to repeat a step. Starting at 1, the graph doubles the number until it reaches at least 100. It runs locally without an LLM or API key.

## How the loop works

```mermaid
flowchart TD
    S([Start]) --> D[Double the number]
    D --> Q{Is the updated number below 100?}
    Q -->|Yes| D
    Q -->|No| F[Finish]
    F --> E([End])
```

In [double_graph.py](double_graph.py), `State` is a typed dictionary with one field, `number`. Each node reads that field and returns an update. LangGraph applies the update before calling `decision`, which chooses the next node.

The key step happens at 64. The next double produces 128, so the router sends 128 to `finish`. The final node returns the same value and its fixed edge leads to `END`.

## Run the exercise

With Python 3.11, run these commands from the repository folder in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe double_graph.py
.\.venv\Scripts\python.exe -m unittest -v
```

On macOS or Linux, create the environment with `python3 -m venv .venv` and use `.venv/bin/python` for the other commands.

### Expected trace

```text
double 2
double 4
double 8
double 16
double 32
double 64
double 128
finish 128
```

## Try different inputs

The script uses `stream` to show each node update. Use `invoke` to get just the final state.

```python
from double_graph import graph

print(graph.invoke({"number": 50}))   # {'number': 100}
print(graph.invoke({"number": 100}))  # {'number': 200}
```

Why does 100 become 200? The entry point is always `double`, so the graph runs that node at least once. To leave inputs of 100 or more unchanged, try moving the first decision before the first doubling.

The [tests](test_double_graph.py) check the full trace, routing at the threshold and input validation. Zero and negative numbers cannot reach 100 by doubling, so the graph rejects them immediately.
