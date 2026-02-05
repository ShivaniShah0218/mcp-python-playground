
"""
    Purpose: Local MCP server for reading different format files
"""

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
from pathlib import Path

from readers.txt import read_txt
from readers.csv import read_csv
from readers.docx import read_docx
from readers.json import read_json
from readers.pdf import read_pdf
from readers.xlsx import read_xlsx
import logging

logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)


logging.info("Starting Local MCP File Reader Server")
server=FastMCP("local-file-reader")

class ReadFileInput(BaseModel):
    path: str

@server.tool()
def read_file(input: ReadFileInput) -> str:
    """
        Reads given file based on its extension
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    logging.info("Reading input file")
    path=Path(input.path).expanduser().resolve()
    logging.info(path)
    if not path.exists():
        logging.error(f"File '{input.path}' does not exist.")
        return f"Error: File '{input.path}' does not exist."
    ext=path.suffix.lower()
    if ext==".txt":
        logging.info("File identified as .txt format")
        return read_txt(path)
    elif ext==".csv":
        logging.info("File identified as .csv format")
        return read_csv(path)
    elif ext==".docx":
        logging.info("File identified as .docx format")
        return read_docx(path)
    elif ext==".json":
        logging.info("File identified as .json format")
        return read_json(path)
    elif ext==".pdf":
        logging.info("File identified as .pdf format")
        return read_pdf(path)
    elif ext==".xlsx":
        logging.info("File identified as .xlsx format")
        return read_xlsx(path)
    else:
        logging.info(f"Unsupported file extension '{ext}'")
        return f"Error: Unsupported file extension '{ext}'. Supported extensions are .txt, .csv, .docx, .json, .pdf, .xlsx."

if __name__=="__main__":
    server.run(transport="stdio")
