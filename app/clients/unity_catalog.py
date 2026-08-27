from app.models.lineage import Lineage


class UnityCatalogClient:

    def __init__(self):
        self._lineage = {
            "customer": {
                "upstream": [
                    "crm.customer_master",
                    "crm.customer_address",
                ],
                "downstream": [
                    "analytics.customer_360",
                    "marketing.customer_segmentation",
                ],
            }
        }

    async def get_lineage(
        self,
        asset_name: str,
    ) -> Lineage:

        data = self._lineage.get(asset_name)

        if data is None:
            raise ValueError(f"Lineage not found for {asset_name}")

        return Lineage(
            asset_name=asset_name,
            upstream=data["upstream"],
            downstream=data["downstream"],
        )
