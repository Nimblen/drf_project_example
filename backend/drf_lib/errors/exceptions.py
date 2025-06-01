from typing import Any, Optional

from src.apps.core.constants import IconTypes


class DomainException(Exception):
    def __init__(
        self,
        code: int,
        ctx: Optional[dict[Any, Any]] = None,
        show: bool = True,
        icon_type: str = IconTypes.ERROR,
        lang_code=None,
        message: str = "",
    ) -> None:
        self.code = code
        self.ctx = ctx
        self.lang_code = lang_code
        self.show = show
        self.icon_type = icon_type
        super().__init__(message)
