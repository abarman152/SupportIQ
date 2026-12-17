"""Load the Markdown knowledge base, tagging each document with its folder."""

import glob
import os
from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_core.documents import Document

from supportiq import config


def fetch_documents(knowledge_base: Path = config.KNOWLEDGE_BASE_DIR) -> list[Document]:
    folders = glob.glob(str(Path(knowledge_base) / "*"))
    documents = []
    for folder in folders:
        doc_type = os.path.basename(folder)
        loader = DirectoryLoader(
            folder, glob="**/*.md", loader_cls=TextLoader, loader_kwargs={"encoding": "utf-8"}
        )
        folder_docs = loader.load()
        for doc in folder_docs:
            doc.metadata["doc_type"] = doc_type
            documents.append(doc)
    return documents
