import pytest

from app.clients.unity_catalog import UnityCatalogClient
from app.services.lineage_service import LineageService


@pytest.mark.asyncio
async def test_get_lineage():

    client = UnityCatalogClient()

    service = LineageService(client)

    result = await service.get_lineage("customer")

    assert result.asset_name == "customer"

    assert "crm.customer_master" in result.upstream

    assert "analytics.customer_360" in result.downstream
