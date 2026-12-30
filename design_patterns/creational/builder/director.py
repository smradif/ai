from builder import ComputerBuilderBase


class Director:
    def build_compter(self, builder: ComputerBuilderBase):
        builder.set_cpu().set_ram().set_storage().set_gpu()
        computer = builder.get_computer()
        return computer.get_info()
