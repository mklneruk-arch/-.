from abc import ABC, abstractmethod

class Document(ABC):
    def prepare_for_printing(self):
        self.print()

    @abstractmethod
    def print(self):
        pass

class PDFDocument(Document):
    def print(self):
        pass

class WordDocument(Document):
    def print(self):
        pass

class ExcelDocument(Document):
    def print(self):
        pass

class DocumentFactory:
    def create_document(self, doc_type):
        if doc_type == "pdf":
            return PDFDocument()
        elif doc_type == "word":
            return WordDocument()
        elif doc_type == "excel":
            return ExcelDocument()
        else:
            raise ValueError("Unknown document type")