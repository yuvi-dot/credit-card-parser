class BaseParser:
    def __init__(self, text: str):
        self.text = text

    def parse(self) -> dict:
        raise NotImplementedError
