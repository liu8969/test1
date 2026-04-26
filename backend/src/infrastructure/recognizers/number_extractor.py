import re


class NumberExtractor:
    """从文本中提取合同号和报关单号"""

    CONTRACT_PATTERN = re.compile(r"[A-Z]{2}\d{8}-\d{2}")
    CUSTOMS_PATTERN = re.compile(r"\d{18}")

    def extract(self, text: str) -> tuple[list[str], list[str]]:
        contract_numbers = list(set(self.CONTRACT_PATTERN.findall(text)))
        customs_numbers = list(set(self.CUSTOMS_PATTERN.findall(text)))
        return contract_numbers, customs_numbers
