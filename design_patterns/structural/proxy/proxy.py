from abc import ABC, abstractmethod

class ReportServiceBase(ABC):
    @abstractmethod
    def get_financial_report(self) -> str:
        pass
    
class ReportService(ReportServiceBase):
    def get_financial_report(self) -> str:
        print("Heavy operation")
        return "QA Financial Data"
    
class ProxyReportService(ReportServiceBase):
    def __init__(self) -> None:
        super().__init__()
        self.__cached_report = None
        self._report_service = None
        
    def get_financial_report(self) -> str:
        print("Getting financial report")
        if self.__cached_report is None:
            print("Report is not found so create it")
            self._report_service = ReportService()
            self.__cached_report = self._report_service.get_financial_report()
        return self.__cached_report