from dataclasses import dataclass


@dataclass
class ApiloOrder:
    is_invoice: bool
    order_number: str
    items: list[dict]

class ApiloClient:
    def __init__(self, client: ApiClient):
        self.client = client
        self.login()

    def login(self):
        pass

    def find_order(self, order_id: str) -> ApiloOrder:
        order_raw = self.client.get("https://developer.apilo.com/rest/api/orders/", {"idExternal": order_id})[0]
        return ApiloOrder(
            is_invoice=order_raw['isInvoice'],
            order_number=order_raw['id'],
            items=order_raw['orderItems']
        )