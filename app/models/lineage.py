from pydantic import BaseModel


class Lineage(BaseModel):
    asset_name: str
    upstream: list[str]
    downstream: list[str]
