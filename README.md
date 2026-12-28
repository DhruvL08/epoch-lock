# epoch-lock

Align noisy event markers and average baseline-corrected signal windows.

Try changing the pre-event offset. Windows crossing either recording boundary are reported separately. Markers use zero-based sample indices.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
{
  "average": [
    0,
    0,
    5,
    2
  ],
  "accepted": 2,
  "dropped": [
    0
  ]
}
```
