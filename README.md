# MCP Python Playground

A minimal MCP (Message/Method Call Protocol) file-reader server and a client that calls it. The server exposes a `read_file` tool that reads different file formats and returns content over an MCP transport (stdio by default). The client demonstrates how to call the tool and process responses.

## Features

- Reads multiple file formats:
  - `.txt`, `.csv`, `.docx`, `.json`, `.pdf`, `.xlsx`
- Small, pluggable reader implementations located in the `readers/` directory (one reader per format).
- Uses `mcp` framework and runs the server with `transport="stdio"` by default.
- Async MCP client in `client.py` that launches and communicates with the server using stdio.

## Requirements

Install dependencies from `requirements.txt`:

Key dependencies:
- `mcp` — MCP framework used to create server/client
- `pydantic` — request/response validation
- `PyPDF2`, `python-docx`, `pandas`, `openpyxl` — backends for PDF, DOCX, Excel, CSV
- `fpdf` — (optional) PDF generation/testing

## Project layout

- `server.py` — MCP server registering the `read_file` tool.
- `client.py` — Async MCP client that launches server and calls `read_file`.
- `readers/` — Reader modules: `txt.py`, `csv.py`, `docx.py`, `json.py`, `pdf.py`, `xlsx.py`.
- `test_files/` — (not included) place sample files here for testing.
- `requirements.txt`, `.gitignore`, `README.md`

## Usage

1. Ensure dependencies are installed:


2. Run the client to call the server and read files:

````````

`client.py` will:
   - Launch the server as a subprocess using stdio transport
   - Initialize an MCP session
   - Call `read_file` for each file found in `test_files/`
   - Log previews (first 200 chars) of file contents to `client.log`

The server registers the `read_file` tool:
- Input model: `ReadFileInput` with `path: str`
- Tool name: `read_file`
- Returns file content as `str` or an error message string.

## Extending / Adding formats

1. Add a new reader function under `readers/`, e.g. `readers/markdown.py` with `def read_markdown(path: str) -> str`.
2. Import and map the extension in `server.py`:

````````

3. Restart the server.

Consider centralizing the extension -> handler mapping if you plan to add many formats.

## Security & Production Notes

- The current server accepts arbitrary file paths. Restrict access to a sandbox/whitelist or validate user-supplied paths before use.
- stdio transport is convenient for local subprocess usage and testing. For production, consider running the MCP server under a supervised process or exposing a secure transport (e.g., an authenticated HTTP endpoint ora secured socket).
- Run the server under a proper process manager and avoid running as an elevated user.

## Troubleshooting

- If a reader fails, check `client.log` for client-side logs and inspect `server.log` stdout/stderr for server errors.
- Ensure file dependencies (e.g., `python-docx`, `PyPDF2`) are installed and compatible with your Python version.


