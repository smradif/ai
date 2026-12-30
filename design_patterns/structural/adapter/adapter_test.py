from adapter import USPaymentAdapter, UKPaymentAdapter

def handle_us_adapter():
    adapter = USPaymentAdapter()
    adapter.process_payment(120.5)
    
def handle_uk_adapter():
    adapter = UKPaymentAdapter()
    adapter.process_payment(120.5)
    
if __name__ == "__main__":
    handle_us_adapter()
    handle_uk_adapter()