# Allow methods overide

from abc import ABC, abstractmethod


class DataExporter(ABC):
    @abstractmethod
    def format_data(self, data: str) -> str:
        pass

    def on_export_complete(self):
        pass

    def clean_data(self, data: str) -> str:
        return data.strip()

    def save_to_disk(self, content: str):
        print(f"Data saved to disk: {content}")

    def export(self, data: str):
        cleaned_data = self.clean_data(data=data)
        formatted_data = self.format_data(data=cleaned_data)
        self.save_to_disk(content=formatted_data)
        self.on_export_complete()


class CsvExporter(DataExporter):
    def format_data(self, data: str) -> str:
        print("Csv exported format data")
        return data.replace(" ", "")


class JsonExporter(DataExporter):
    def format_data(self, data: str) -> str:
        print("Json exported format data")
        return f'{{"value": "{data}"}}'

    def on_export_complete(self):
        print(f"JSON schema validated.")
