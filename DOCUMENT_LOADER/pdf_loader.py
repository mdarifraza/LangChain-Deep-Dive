from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('python_interview.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)

#from langchain_docling import DoclingLoader use doclingLoader
