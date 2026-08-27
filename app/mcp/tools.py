from mcp.server.fastmcp import FastMCP

from app.clients.unity_catalog import UnityCatalogClient
from app.services.lineage_service import LineageService

mcp = FastMCP("Data Governance MCP")


catalog_client = UnityCatalogClient()

lineage_service = LineageService(catalog_client)


@mcp.tool()
async def get_lineage(
    asset_name: str,
) -> dict:
    """
    Get upstream and downstream lineage
    for an enterprise data asset.
    """

    lineage = await lineage_service.get_lineage(asset_name)

    return lineage.model_dump()
