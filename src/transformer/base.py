from abc import ABC


class BaseTransformer(ABC):
    required_fields = []

    def validate_required_fields(self, row: dict) -> None:
        for field in self.required_fields:
            if field not in row or row[field] in [None, ""]:
                raise ValueError(f"Missing required field: {field}")

    @staticmethod
    def optional_string(value):
        if value in [None, ""]:
            return None
        return str(value).strip()

    @staticmethod
    def optional_float(value):
        if value in [None, ""]:
            return None
        return float(value)