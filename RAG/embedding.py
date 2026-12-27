from langchain_ollama import OllamaEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

#step1 conver text to vector

embeddings = OllamaEmbeddings(model="nomic-embed-text")

