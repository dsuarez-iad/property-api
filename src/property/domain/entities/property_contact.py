from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from ..value_objects.property_id import PropertyId


class ContactRole(str, Enum):
    SELLER = "seller"
    PRINCIPAL = "principal"
    BUYER = "buyer"


@dataclass(frozen=True)
class PropertyContactId:
    value: UUID

    @classmethod
    def generate(cls) -> "PropertyContactId":
        return cls(uuid4())

    def __str__(self) -> str:
        return str(self.value)


@dataclass
class PropertyContact:
    contact_id: PropertyContactId
    property_id: PropertyId
    physical_person_id: str
    roles: list[ContactRole] = field(default_factory=list)
    tax_identification_number: Optional[str] = None
    partner_name: Optional[str] = None

    @classmethod
    def create_principal(
        cls,
        property_id: PropertyId,
        physical_person_id: str,
    ) -> "PropertyContact":
        return cls(
            contact_id=PropertyContactId.generate(),
            property_id=property_id,
            physical_person_id=physical_person_id,
            roles=[ContactRole.PRINCIPAL],
        )

    def add_role(self, role: ContactRole) -> None:
        if role not in self.roles:
            self.roles.append(role)

    def remove_role(self, role: ContactRole) -> None:
        self.roles = [r for r in self.roles if r != role]

    def get_roles(self) -> list[ContactRole]:
        return list(self.roles)
