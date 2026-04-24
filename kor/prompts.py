"""Code to dynamically generate appropriate LLM prompts."""
from __future__ import annotations

from typing import Any, List, Optional, Tuple

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_core.prompt_values import PromptValue
from langchain_core.prompts import BasePromptTemplate, PromptTemplate
from pydantic import ConfigDict

from kor.encoders import Encoder
from kor.encoders.encode import InputFormatter, encode_examples, format_text
from kor.examples import generate_examples
from kor.extraction.parser import KorParser
from kor.nodes import Object
from kor.type_descriptors import TypeDescriptor

from .validators import Validator

DEFAULT_INSTRUCTION_TEMPLATE = PromptTemplate(
    input_variables=["type_description", "format_instructions"],
    template=(
        "Your goal is to extract structured information from the user's input that"
        " matches the form described below. When extracting information please make"
        " sure it matches the type information exactly. Do not add any attributes that"
        " do not appear in the schema shown below.\n\n"
        "{type_description}\n\n"
        "{format_instructions}\n\n"
    ),
)


class ExtractionPromptValue(PromptValue):
    """Integration with langchain prompt format."""

    string: str
    messages: List[BaseMessage]

    model_config = ConfigDict(
        extra="forbid",
        arbitrary_types_allowed=True,
    )

    def to_string(self) -> str:
        """Format the prompt to a string."""
        pass

    def to_messages(self) -> List[BaseMessage]:
        """Get materialized messages."""
        pass


class ExtractionPromptTemplate(BasePromptTemplate):
    """Extraction prompt template."""

    encoder: Encoder
    node: Object
    type_descriptor: TypeDescriptor
    input_formatter: InputFormatter
    instruction_template: PromptTemplate

    model_config = ConfigDict(
        extra="forbid",
        arbitrary_types_allowed=True,
    )

    def format_prompt(  # type: ignore[override]
        self,
        text: str,
    ) -> PromptValue:
        """Format the prompt."""
        pass

    def format(self, **kwargs: Any) -> str:
        """Implementation of deprecated format method."""
        pass

    @property
    def _prompt_type(self) -> str:
        """Prompt type."""
        pass

    def to_string(self, text: str) -> str:
        """Format the template to a string."""
        pass

    def to_messages(self, text: str) -> List[BaseMessage]:
        """Format the template to chat messages."""
        pass

    def generate_encoded_examples(self, node: Object) -> List[Tuple[str, str]]:
        """Generate encoded examples."""
        pass

    def format_instruction_segment(self, node: Object) -> str:
        """Generate the instruction segment of the extraction."""
        pass


# PUBLIC API


def create_langchain_prompt(
    schema: Object,
    encoder: Encoder,
    type_descriptor: TypeDescriptor,
    *,
    validator: Optional[Validator] = None,
    input_formatter: InputFormatter = None,
    instruction_template: Optional[PromptTemplate] = None,
) -> ExtractionPromptTemplate:
    """Create a langchain style prompt with specified encoder."""
    pass
