from strategy import DebitPayment, MasterPayment, VisaPayment, PaymentsManager

def handle_payments():
    
    debit = DebitPayment()
    master = MasterPayment()
    visa = VisaPayment()
    manager = PaymentsManager(debit)
    manager.pay(5)
    
    manager.set_payment_strategy(master)
    manager.pay(6)
    
    manager.set_payment_strategy(visa)
    manager.pay(7)
    
    
if __name__ == "__main__":
    handle_payments()