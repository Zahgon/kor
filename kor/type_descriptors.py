"""Code that takes an Object schema and outputs a string that describes its schema.

Without fine-tuning the LLM, the quality of the response may end up depending
on details such as the schema description in the prompt.

Users can implement their own type descriptors or customize an existing one
using inheritance and over-loading and provide the type-descriptors to
the create_extraction_chain function.
"""
import abc
from typing import Any, Iterable, List, TypeVar, Union

from kor.nodes import (
    AbstractSchemaNode,
    AbstractVisitor,
    Bool,
    Number,
    Object,
    Selection,
    Text,
)

T = TypeVar("T")

# PUBLIC API


class TypeDescriptor(AbstractVisitor[T], abc.ABC):
    """Abstract interface for a type-descriptor.

    A type-descriptor is responsible for taking in a schema and outputting its type
    as a string. The description is used to help the LLM generate structured output.

    A type-descriptor is a visitor that can be used to traverse the schema recursively.
    """

    @abc.abstractmethod
    def describe(self, node: Object) -> str:
        """Take in node and describe its type as a string."""
        pass


class BulletPointDescriptor(TypeDescriptor[Iterable[str]]):
    """Generate a bullet point style schema description."""

    def visit_default(self, node: "AbstractSchemaNode", **kwargs: Any) -> List[str]:
        """Default action for a node."""
        pass

    def visit_object(self, node: Object, **kwargs: Any) -> List[str]:
        """Visit an object node."""
        pass

    def describe(self, node: Object) -> str:
        """Describe the type of the given node."""
        pass


class TypeScriptDescriptor(TypeDescriptor[Iterable[str]]):
    """Generate a typescript style schema description."""

    def visit_default(self, node: "AbstractSchemaNode", **kwargs: Any) -> List[str]:
        """Default action for a node."""
        pass

    def visit_object(self, node: Object, **kwargs: Any) -> List[str]:
        """Visit an object node."""
        pass

    def describe(self, node: "Object") -> str:
        """Describe the node type in TypeScript notation."""
        pass


def initialize_type_descriptors(
    type_descriptor: Union[TypeDescriptor, str]
) -> TypeDescriptor:
    """Initialize the type descriptors."""
    pass
