# AdventOfCode-python
Make sure your Advent of Code session token is stored in a `.env` file

This project uses `uv`, the [extremely fast Python package and project manager](https://docs.astral.sh/uv/).

Store your Advent of Code session ID in a plaintext file called `token` (no extension!) here: `C:\Users\<user>\.config\aocd`

*Note: last line of input file does end with a newline character*

## Helpful Commands
`Set-ExecutionPolicy Unrestricted -Scope Process` if you are getting a "*Activate.ps1 cannot be loaded because running scripts is disabled on this system.*" error

`uv self update` to update the UV tool

`uv add X` to install dependency X

`uv remove X` to remove dependecy X

`uv run 2026/01/main.py` to run a file

`uv cache clear` for when you get hardlink errors when trying to add dependencies

`uv run --env-file .env --no-project --with advent-of-code-data aocd 1 2026 > 2026/01/input.txt` to save your personal input for a given day (Make sure to git ignore these files. They should not be included in source control.)

`uv run --env-file .env 2026/01/main.py` for using a targeted environment variable
