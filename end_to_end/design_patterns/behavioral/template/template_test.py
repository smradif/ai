from template import CsvExporter, JsonExporter

def handle_export():
    csv = CsvExporter()
    json = JsonExporter()
    
    print("Csv exporter")
    csv.export('new text')
    
    print("-----------------")
    print("Json Exporter")
    json.export("new text")
    
    
if __name__ == "__main__":
    handle_export()