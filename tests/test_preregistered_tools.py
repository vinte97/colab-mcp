import asyncio

import pytest
from fastmcp import Client

from colab_mcp import session


class _MockWss:
    def __init__(self):
        self.connection_live = asyncio.Event()
        self.token = "test-token"
        self.port = 1234


@pytest.fixture
def mock_wss():
    return _MockWss()


NOTEBOOK_TOOLS = {
    "get_cells",
    "add_code_cell",
    "add_text_cell",
    "update_cell",
    "run_code_cell",
    "delete_cell",
    "move_cell",
}


@pytest.mark.asyncio
async def test_disconnected_proxy_lists_notebook_tools(mock_wss):
    proxy_client = session.ColabProxyClient(mock_wss)
    client = proxy_client.client_factory()
    async with client:
        names = {tool.name for tool in await client.list_tools()}
    assert NOTEBOOK_TOOLS <= names


@pytest.mark.asyncio
async def test_stub_tool_explains_missing_browser_connection():
    client = Client(session._make_stub_server())
    async with client:
        result = await client.call_tool("get_cells", {})
    text = result.content[0].text
    assert "open_colab_browser_connection" in text


@pytest.mark.asyncio
async def test_stub_add_code_cell_matches_colab_required_args():
    client = Client(session._make_stub_server())
    async with client:
        tools = {tool.name: tool for tool in await client.list_tools()}
    required = set(tools["add_code_cell"].inputSchema.get("required", []))
    assert required == {"cellIndex", "language", "code"}
    assert tools["get_cells"].outputSchema is None
