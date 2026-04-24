from __future__ import annotations

from typing import List, Optional

from langchain_core.output_parsers import BaseOutputParser
from pydantic import ConfigDict

from kor.encoders import Encoder
from kor.exceptions import ParseError
from kor.extraction.typedefs import Extraction
from kor.nodes import Object
from kor.validators import Validator


class KorParser(BaseOutputParser[Extraction]):
    """A Kor langchain parser integration.

    This parser can use any of Kor's encoders to support encoding/decoding
    different data formats.
    """

    encoder: Encoder
    schema_: Object
    validator: Optional[Validator] = None
    model_config = ConfigDict(arbitrary_types_allowed=True)

    @property
    def _type(self) -> str:
        """Declare the type property."""
        pass

    def parse(self, text: str) -> Extraction:
        """Parse the text."""
        pass

    model_config = ConfigDict(
        extra="forbid",
        arbitrary_types_allowed=True,
    )
