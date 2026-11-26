from abc import ABC, abstractmethod


class Device(ABC):
    @abstractmethod
    def print_document(self, document):
        pass

    @abstractmethod
    def scan(self, document):
        pass

    @abstractmethod
    def send_fax(self, document):
        pass


class MultifunctionPrinter(Device):
    def print_document(self, document):
        print(f"Multifunction printer printing {document}")

    def scan(self, document):
        print(f"Multifunction printer scanning {document}")

    def send_fax(self, document):
        print(f"Multifunction printer faxing {document}")


class SimplePrinter(Device):
    def print_document(self, document):
        print(f"Simple printer printing {document}")

    def scan(self, document):
        raise NotImplementedError("A simple printer can't scan")

    def send_fax(self, document):
        raise NotImplementedError("A simple printer can't send faxes")


if __name__ == "__main__":
    MultifunctionPrinter().scan("contract.pdf")

    simple = SimplePrinter()
    simple.print_document("contract.pdf")
    try:
        simple.scan("contract.pdf")
    except NotImplementedError as error:
        print(f"Error: {error}")
