# Фильтр для пользователей
from typing import Annotated

from ninja import Field, FilterLookup, FilterSchema


class UserFilterSchema(FilterSchema):
    search: Annotated[
        str | None,
        FilterLookup([
            "phone__icontains",
            "first_name__icontains",
            "email__icontains",
        ]),
    ] = Field(None, description="Search by phone, first name, or email")
