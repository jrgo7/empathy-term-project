# emo-gcc

## Installation and running for development

```bash
uv sync
uv run main.py <gcc params>
```

NOTE: [You must supply a Gemini API key](https://aistudio.google.com/app/api-keys) to be able to make API calls to Gemini. Currently, you'd need to place the set the key as a string in [traceback_interpreter.py], but we'll make this more convenient later down the line.

## Building as an executable

```bash
uv sync
uv run pyinstaller --onefile main.py --name "emogcc"
```

