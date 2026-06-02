from allegro import CustomerReturn, AllegroClient
from apilo import ApiloClient
from dataclasses import dataclass

@dataclass
class ReturnItem:
    sku: str
    ean: str
    quantity: int

@dataclass
class ReturnForm:
    date: str
    items: list[ReturnItem]
    total: float
    allegro_return_number: str
    allegro_buyer_name: str
    sale_date: str
    receipt_number: str
    receipt_print_number: str
    reason: str

class ReturnsProcessor():
    def __init__(self,
                 allegro: AllegroClient,
                 wfirma: WfirmaClient,
                 apilo: ApiloClient,
                 saver: Saver,
                 archiver: Archiver
                 ):
        self.allegro = allegro
        self.wfirma = wfirma
        self.apilo = apilo
        self.saver = saver
        self.archiver = archiver

    def run(self, first: str, last: str):
        for customer_return in self.allegro.get_returns(first, last):
            self._process_return(customer_return)

    def _process_return(self, customer_return: CustomerReturn):
        order = self.apilo.find_order(customer_return.order_id)
        if order.is_invoice:
            pass
        #get returns
        #get returned items ean by sku between allegro and apilo
        receipt = self.wfirma.get_receipt(order.order_number)
        items = []
        return_form = ReturnForm(
            date=customer_return.return_date,
            sale_date=customer_return.sale_date,
            items=items,
            total=customer_return.total,
            allegro_return_number=customer_return.return_number,
            allegro_buyer_name=customer_return.client_name,
            receipt_number=receipt.number,
            receipt_print_number=receipt.print_number,
            reason=customer_return.reason
        )

        self.saver.save(return_form)
        self.archiver.archive(return_form)
