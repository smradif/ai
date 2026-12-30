from proxy import ProxyReportService

def test_proxy_pattern():
    proxy = ProxyReportService()
    print("First call")
    proxy.get_financial_report()
    
    print("-------------------")
    print("Second call should be from the cache")
    proxy.get_financial_report()
    
    
if __name__ == "__main__":
    test_proxy_pattern()