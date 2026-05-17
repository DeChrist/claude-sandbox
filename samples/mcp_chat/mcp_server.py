from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


# tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the content of a document given its name and return the content as a string.",
)
def read_document(
    doc_id: str = Field(description="Id of the document to read, e.g. 'deposition.md'"),
) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with id '{doc_id}' not found.")
    return docs[doc_id]


# TODO: Write a tool to edit a doc
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the document content with a new string. The tool should take in the document id, the string to be replaced, and the new string as input and return the updated document content as a string.",
)
def edit_document(
    doc_id: str = Field(description="Id of the document to edit, e.g. 'deposition.md'"),
    old_string: str = Field(
        description="The string in the document content to be replaced; must be an exact match to a substring in the document content including whitespace and punctuation"
    ),
    new_string: str = Field(
        description="The new string to replace the old string in the document content"
    ),
) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with id '{doc_id}' not found.")
    if old_string not in docs[doc_id]:
        raise ValueError(f"String '{old_string}' not found in document '{doc_id}'.")
    updated_content = docs[doc_id].replace(old_string, new_string)
    docs[doc_id] = updated_content
    return updated_content


@mcp.resource(
    uri="docs://documents",
    description="List all available document ids.",
    mime_type="application/json",
)
def list_docs() -> list[str]:
    return list(docs.keys())


# TODO: Write a resource to return the contents of a particular doc
@mcp.resource(
    uri="docs://document/{doc_id}",
    description="Return the content of a particular document given its id.",
    mime_type="text/plain",
)
def get_doc_content(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with id '{doc_id}' not found.")
    return docs[doc_id]


# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
