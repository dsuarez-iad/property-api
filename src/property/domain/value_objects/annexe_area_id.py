import uuid


class AnnexeAreaId:
    def __init__(self, value: str) -> None:
        self.value = value

    @classmethod
    def generate(cls) -> "AnnexeAreaId":
        return cls(str(uuid.uuid4()))

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AnnexeAreaId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
