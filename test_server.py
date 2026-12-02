import asyncio
from fastmcp import Client
from server import mcp  # Import your server instance

async def test():
    # Use in-memory transport, fastest
    async with Client(mcp) as client:
        print("✅ Connected to server")

        # 1. List all tools
        tools = await client.list_tools()
        print(f"\n📦 Available tools ({len(tools)}):")
        for t in tools:
            print(f"  - {t.name}: {t.description}")

        # 2. Call get_tech_stack
        print("\n🔧 Testing get_tech_stack:")
        result = await client.call_tool("get_tech_stack", {})
        print(result.data)

        # 3. Call get_upcoming_updates
        print("\n🔧 Testing get_upcoming_updates:")
        result = await client.call_tool("get_upcoming_updates", {})
        print("structured:", getattr(result, "structured_content", None))
        print("content:", result.content)

        # 4. Read resource
        print("\n📄 Testing resource mme://project/context:")
        resource = await client.read_resource("mme://project/context")
        print(resource[0].text[:200] + "...")

if __name__ == "__main__":
    asyncio.run(test())