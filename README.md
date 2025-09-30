Project Title: Automated Legal Document Analysis using Retrieval-Augmented Generation (RAG)

Description:
This project is an AI-powered legal assistant designed to analyze and provide concise information about punishments for crimes under Indian law. Leveraging Retrieval-Augmented Generation (RAG), it combines advanced document retrieval with generative AI to give accurate, context-aware legal insights.

The system works in three key steps:

Embedding Legal Documents: Legal text from the Bharatiya Nyaya Sanhita (BNS) and BNSS is converted into vector embeddings using a HuggingFace model, allowing semantic understanding of legal sections.

Retrieval via Vector Search: When a user queries a crime (e.g., theft, fraud), the system performs a similarity search over the vectorized legal corpus using Pinecone, retrieving the most relevant legal sections related to the query.

Generative Summarization: A Google Gemini LLM model processes the retrieved sections and generates a summarized, human-readable response explaining punishments and relevant legal context.

The system is implemented with Streamlit for an interactive web interface, enabling users to input queries and receive detailed, legally-informed responses. This solution modernizes access to legal information by replacing manual searching through voluminous legal documents with a fast, AI-driven approach.

Key Features:

Semantic search across BNS and BNSS legal texts.

AI-driven summarization of relevant legal sections.

Interactive query interface for real-time responses.

Designed for Indian law context with up-to-date legal codes.

Technologies Used:

Python, Streamlit

HuggingFace Embeddings

Pinecone Vector Database

Google Gemini Generative AI

Dotenv for secure environment management

Impact:
JusticeAI streamlines legal research, helping law professionals, students, and the public quickly understand applicable punishments and sections under the modern Indian legal framework, eliminating manual searching.
