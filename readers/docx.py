"""
    Purpose: Function for reading .docx files
"""
import logging
logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_docx(path:str)->str:
    """
        Reads given .docx file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    from docx import Document
    logging.info(f"Reading .docx file from path: {path}")
    doc=Document(path)
    return "\n".join(p.text for p in doc.paragraphs)
