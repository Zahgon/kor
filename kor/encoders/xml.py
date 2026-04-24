from collections import defaultdict
from html.parser import HTMLParser
from typing import Any, DefaultDict, Dict, List, Mapping, Optional, Sequence, Union

from kor.encoders.typedefs import Encoder

LiteralType = Union[str, int, float]


def _write_literal(tag_name: str, value: LiteralType) -> str:
    """Write literal."""
    pass


def _write_list(tag_name: str, values: Sequence[LiteralType]) -> str:
    """Write list."""
    pass


def _write_dict(tag_name: str, data: Mapping[str, Any]) -> str:
    """Write a dict."""
    pass


def _write_tag(
    tag_name: str, data: Union[LiteralType, Sequence[LiteralType], Mapping[str, Any]]
) -> str:
    """Write a tag."""
    pass


class TagParser(HTMLParser):
    def __init__(self) -> None:
        """A heavy-handed solution, but it's fast for prototyping.

        Might be re-implemented later to restrict scope to the limited grammar, and
        more efficiency.

        Uses an HTML parser to parse a limited grammar that allows
        for syntax of the form:

            INPUT -> JUNK? VALUE*
            JUNK -> JUNK_CHARACTER+
            JUNK_CHARACTER -> whitespace | ,
            VALUE -> <IDENTIFIER>DATA</IDENTIFIER> | OBJECT
            OBJECT -> <IDENTIFIER>VALUE+</IDENTIFIER>
            IDENTIFIER -> [a-Z][a-Z0-9_]*
            DATA -> .*

        Interprets the data to allow repetition of tags and recursion
        to support representation of complex types.

        ^ Just another approximately wrong grammar specification.
        """
        super().__init__()

        self.parse_data: DefaultDict[str, List[Any]] = defaultdict(list)
        self.stack: List[DefaultDict[str, List[str]]] = [self.parse_data]
        self.success = True
        self.depth = 0
        self.data: Optional[str] = None

    def handle_starttag(self, tag: str, attrs: Any) -> None:
        """Hook when a new tag is encountered."""
        pass

    def handle_endtag(self, tag: str) -> None:
        """Hook when a tag is closed."""
        pass

    def handle_data(self, data: str) -> None:
        """Hook when handling data."""
        pass


# PUBLIC API


class XMLEncoder(Encoder):
    """Experimental XML encoder to encode and decode data.

    .. warning::
        This encoder is not recommended for usage, at least not without further
        benchmarking for your use-case.

    The decoder re-interprets all data types as lists, which makes validating
    and using parser results more involved. It's unclear whether the encoder
    offers more advantages over other encoders (e.g., JSON or CSV).

    The encoder would encode the following dictionary

    .. code-block:: JSON

        {
            "color": ["red", "blue"],
            "height": ["6.1"],
            "width": ["3"],
        }

    As:

    .. code-block:: XML

        <color>red</color><height>6.1</height><width>3</width><color>blue</color>

    A tag be repeated multiple times to represent multiple list elements.
    """

    def encode(self, obj: Mapping[str, Any]) -> str:
        """Encode the object as XML."""
        pass

    def decode(self, text: str) -> Dict[str, List[str]]:
        """Decode the XML as an object."""
        pass

    def get_instruction_segment(self) -> str:
        """Format the instructions segment."""
        pass
