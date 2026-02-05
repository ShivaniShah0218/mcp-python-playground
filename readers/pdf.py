"""
    Purpose: Function for reading .pdf files
"""
import logging
logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_pdf(path:str)->str:
    """
        Reads given .pdf file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    from PyPDF2 import PdfReader
    logging.info(f"Reading .pdf file from path: {path}")
    reader=PdfReader(path)
    return "\n".join(page.extract_text() for page in reader.pages)
