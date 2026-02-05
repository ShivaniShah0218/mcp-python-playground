"""
    Purpose: Function for reading .txt files
"""
import logging
logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)
def read_txt(path:str)->str:
    """
        Reads given .txt file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    logging.info(f"Reading .txt file from path: {path}")
    with open(path,"r", encoding="utf-8") as f:
        return f.read()