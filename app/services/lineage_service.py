from app.clients.unity_catalog import UnityCatalogClient
from app.models.lineage import Lineage


class LineageService:

    def __init__(
        self,
        catalog_client: UnityCatalogClient,
    ):
        self.catalog_client = catalog_client

    async def get_lineage(
        self,
        asset_name: str,
    ) -> Lineage:

        asset_name = asset_name.strip().lower()

        if not asset_name:
            raise ValueError("Asset name cannot be empty")

        return await self.catalog_client.get_lineage(asset_name)
