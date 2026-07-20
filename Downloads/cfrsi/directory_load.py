from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
loader = DirectoryLoader(
    path = "C:\\Users\\Ambika\\Downloads\\cfrsi\\Books",
    glob = '*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)
print(document.page_content[:200])
   