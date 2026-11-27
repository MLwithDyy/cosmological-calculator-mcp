import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server = StdioServerParameters(command=sys.executable, args=["cosmology_server.py"])
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            tools = await session.list_tools()
            print("Tools aktif:", [t.name for t in tools.tools])
            
            for nama_tool in ["hitung_jarak_kosmologi", "hitung_waktu_kosmologi", "bandingkan_hubble_tension"]:
                res = await session.call_tool(nama_tool, {"z": 1.5})
                print(f"\n--- {nama_tool} (is_error: {res.is_error}) ---")
                print(res.content[0].text)

asyncio.run(main())