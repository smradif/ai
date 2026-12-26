class Computer:
    __cpu = None
    __ram = None
    __storage = None
    __gpu = None

    def set_cpu(self, cpu: str):
        self.__cpu = cpu

    def set_ram(self, ram: str):
        self.__ram = ram

    def set_storage(self, storage: str):
        self.__storage = storage

    def set_gpu(self, gpu: str):
        self.__gpu = gpu

    def get_info(self):
        return {"CPU": self.__cpu, "RAM": self.__ram, "Storage": self.__storage, "GPU": self.__gpu}

    def display_info(self):
        if self.__cpu is not None:
            print(f"CPU - {self.__cpu}")
        if self.__ram is not None:
            print(f"RAM - {self.__ram}")
        if self.__storage is not None:
            print(f"STORAGE - {self.__storage}")
        if self.__gpu is not None:
            print(f"GPU - {self.__gpu}")
