"""
    Purpose: Function for reading .csv files
"""
import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_csv(path:str)->str:
    """
        Reads given .csv file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    logging.info(f"Reading .csv file from path: {path}")
    df=pd.read_csv(path)
    return df.to_string()
