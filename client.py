"""
    Purpose: Defining MCP Client for file reader
"""

import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    filename="client.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s",
)
# Folder with sample files
folder_path="test_files"
folder = Path(folder_path).expanduser().resolve()
files = list(folder.glob("*"))

async def main():
    server_params= StdioServerParameters(
            command="python",
            args=["server.py"],)
    
    async with stdio_client(server_params) as (read,write):
        async with ClientSession(read,write) as session:
            logging.info("Initializing MCP handshake")
            await session.initialize()
            logging.info("Calling MCP tool to read files")
            for file in files:
                try:
                    logging.info(f"Reading file: {file}")
                    result=await session.call_tool("read_file",{"input":{"path" : str(Path(file).resolve())}},)
                    logging.info("MCP responses are structured")
                    content=result.content[0].text
                    logging.info("File contents:\n")
                    # For large files, print first 200 chars
                    preview = content[:200] + ("..." if len(content) > 200 else "")
                    logging.info(f"\n=== {file.name} ===\n{preview}")
                  
                except Exception as e:
                    logging.info(f"\n=== {file.name} ===\nError reading file: {e}")
                    

if __name__=="__main__":
    logging.info("Client started")
    asyncio.run(main())