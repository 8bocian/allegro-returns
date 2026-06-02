from dataclasses import dataclass
from typing import Any


@dataclass
class CustomerReturn:
    id: str
    created_at: str
    order_id: str
    total: float
    return_date: str
    return_number: str
    client_name: str
    sale_date: str
    reason: str #pierwsza z wystapien
    items: list[dict]

class AllegroClient():
    def __init__(self, client: ApiClient):
        self.client = client
        self.login()

    def login(self):
        pass

    def get_customer_returns(self, params: dict[str, Any]) -> list[CustomerReturn]:
        raw_data = self.client.get("/order/customer-returns", params)
        return [
            CustomerReturn(
                id=raw_return['id'],
                created_at=raw_return['createdAt'],
                order_id=raw_return['orderId'],
                total=sum(
                    float(item['price']['amount']) for item in raw_return['items']
                ),
                return_date=raw_return['createdAt'],
                return_number=raw_return['referenceNumber'],
                client_name=raw_return['buyer']['login'],
                sale_date="None",
                reason=raw_return['items'][0]['reason']['userComment'],
                items=raw_return['items']
            ) for raw_return in raw_data
        ]

    def get_returns(self, first: str, last: str):
        first_return = self.get_customer_returns({"customerReturnId": first})[0]
        last_return = self.get_customer_returns({"customerReturnId": last})[0]

        total_returns = self.get_customer_returns(params={
            "createdAt.lte": first_return.created_at,
            "createdAt.gte": last_return.created_at,
        })

        return total_returns
