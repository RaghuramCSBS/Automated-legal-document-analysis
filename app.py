from dotenv import load_dotenv
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Pinecone 
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
import os
import streamlit as st

load_dotenv()

local_model_path = "./embedding_model"

hf_embeddings = HuggingFaceEmbeddings(
    model_name=local_model_path,   #Max Input Length: Typically around 512 tokens,Embedding Dimension: 768
    model_kwargs={'device': 'cpu'},  
    encode_kwargs={'normalize_embeddings': True}
)

os.environ["PINECONE_API_KEY"] = os.getenv('Pinecone')
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("langchain")

index = Pinecone.from_existing_index(
    index_name="law",
    embedding=hf_embeddings
)

st.title('JusticeAI')
query=st.text_input(label = "Enter a crime to find out its corresponding punishments.", placeholder="Enter the crime (e.g., theft, fraud)...")
response=""

if query:
    st.write("Response:")

    matching_results=index.similarity_search(query,k=3)

    model = ChatGoogleGenerativeAI(model="gemini-2.5-pro",google_api_key=os.getenv('GOOGLE_API_KEY'))

    prompt=ChatPromptTemplate.from_messages([('system','you are layer in india you provide informations to client about punishment crime according to indain law and remember The Indian Penal Code (IPC) was replaced by the Bharatiya Nyaya Sanhita (BNS) on July 1, 2024. The BNSS is one that replaced the colonial-era IPC, the Code of Criminal Procedure (CrPC) and client provide all section in BNS and BNSS related to his crime you summarize it'),
    ('human','{query1}, answer the above question using following sections related to crime from BNS and BNSS {matching}')])

    chain=prompt|model|StrOutputParser()

    response=chain.invoke({'query1': query, 'matching': matching_results})

st.write(response)