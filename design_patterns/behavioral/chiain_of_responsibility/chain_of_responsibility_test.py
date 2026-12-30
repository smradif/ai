from chain_of_responsibility import Director, Manager, ExecutiveDirector, ExpensesReport

def handle_manager_approval():
    manager = Manager()
    director = Director()
    executive = ExecutiveDirector()
    report = ExpensesReport(description="Report", amount=1000)
    
    manager.set_next_approver(next_approver=director).set_next_approver(next_approver=executive)
    manager.process_request(report=report)
    
def handle_director_approval():
    manager = Manager()
    director = Director()
    executive = ExecutiveDirector()
    report = ExpensesReport(description="Report", amount=10000)
    
    manager.set_next_approver(next_approver=director).set_next_approver(next_approver=executive)
    manager.process_request(report=report)
    
def handle_executive_approval():
    manager = Manager()
    director = Director()
    executive = ExecutiveDirector()
    report = ExpensesReport(description="Report", amount=100000)
    
    manager.set_next_approver(next_approver=director).set_next_approver(next_approver=executive)
    manager.process_request(report=report)

if __name__ == "__main__":
    handle_manager_approval()
    handle_director_approval()
    handle_executive_approval()