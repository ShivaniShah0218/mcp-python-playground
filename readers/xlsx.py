"""
    Purpose: Function for reading .xlsx files
"""
import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_xlsx(path:str)->str:
    """
        Reads given .xlsx file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    logging.info(f"Reading .xlsx file from path: {path}")
    sheets=pd.read_excel(path,sheet_name=None)
    output=[]
    logging.info(f"Found sheets: {list(sheets.keys())}")
    for sheet_name, df in sheets.items():
        output.append(f"Sheet: {sheet_name}\n{df.to_string()}\n")


    return "\n".join(output)

