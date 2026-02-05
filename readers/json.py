"""
    Purpose: Function for reading .json files
"""
import logging
logging.basicConfig(
    level=logging.INFO,
    filename="server.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)

def read_json(path:str)->str:
    """
        Reads given .json file
        Input: path of the file in str
        Output: Returns content of the file in str
    """
    import json
    logging.info(f"Reading .json file from path: {path}")
    with open(path, 'r') as file:
        data = json.load(file)
    return json.dumps(data, indent=2, ensure_ascii=False)
