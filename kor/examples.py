"""Module for code that generates examples for a given input.

At the moment, this code only has a simple implementation that concatenates all the
examples, but one may want to select or generate examples in a smarter way, or take
into account the finite size of the context window and limit the number of examples.

The code uses a default encoding of XML. This encoding should match the parser.
"""
from typing import Any, List, Tuple

from kor.nodes import (
    AbstractSchemaNode,
    AbstractVisitor,
    ExtractionSchemaNode,
    Object,
    Option,
    Selection,
    TypeVar,
)

T = TypeVar("T")


class SimpleExampleAggregator(AbstractVisitor[List[Tuple[str, str]]]):
    """Use to visit node and all of its descendants and aggregates all examples."""

    def visit_option(self, node: "Option", **kwargs: Any) -> List[Tuple[str, str]]:
        """Should not visit Options directly."""
        pass

    @staticmethod
    def _assemble_output(node: AbstractSchemaNode, data: Any) -> Any:
        """Assemble the output data according to the type of the node."""
        pass

    def visit_object(self, node: "Object", **kwargs: Any) -> List[Tuple[str, str]]:
        """Implementation of an object visitor."""
        pass

    def visit_selection(
        self, node: "Selection", **kwargs: Any
    ) -> List[Tuple[str, str]]:
        """Selection visitor."""
        pass

    def visit_default(
        self, node: "AbstractSchemaNode", **kwargs: Any
    ) -> List[Tuple[str, str]]:
        """Default visitor implementation."""
        pass

    def visit(self, node: "AbstractSchemaNode") -> List[Tuple[str, str]]:
        """Entry-point."""
        pass


# PUBLIC API


def generate_examples(node: AbstractSchemaNode) -> List[Tuple[str, str]]:
    """Generate examples for a given element.

    A rudimentary implementation that simply concatenates all available examples
    from the components across the entire element tree.

    Does not provide a way to impose constraints (e.g., select a subset of examples
    to meet a constraint on the overall number of tokens.)

    Args:
        node: AbstractInput

    Returns:
        list of 2-tuples containing input, output pairs
    """
    pass
