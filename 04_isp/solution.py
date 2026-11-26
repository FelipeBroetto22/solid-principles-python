from abc import ABC, abstractmethod


class Printable(ABC):
    @abstractmethod
    def print_document(self, document):
        pass


class Scannable(ABC):
    @abstractmethod
    def scan(self, document):
        pass


class Faxable(ABC):
    @abstractmethod
    def send_fax(self, document):
        pass


class SimplePrinter(Printable):
    def print_document(self, document):
        print(f"Simple printer printing {document}")


class MultifunctionPrinter(Printable, Scannable, Faxable):
    def print_document(self, document):
        print(f"Multifunction printer printing {document}")

    def scan(self, document):
        print(f"Multifunction printer scanning {document}")

    def send_fax(self, document):
        print(f"Multifunction printer faxing {document}")


if __name__ == "__main__":
    simple = SimplePrinter()
    simple.print_document("contract.pdf")

    multifunction = MultifunctionPrinter()
    multifunction.print_document("contract.pdf")
    multifunction.scan("contract.pdf")
    multifunction.send_fax("contract.pdf")
