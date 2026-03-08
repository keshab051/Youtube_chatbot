from youtube_transcript_api import YouTubeTranscriptApi,TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS                                         
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda


from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "mistralai/Mistral-7B-Instruct-v0.2",
    task = "text-generation",
    # provider="hf-inference" 

)
model = ChatHuggingFace(llm=llm)
parser = StrOutputParser()

embeddings = HuggingFaceEndpointEmbeddings(
model = "sentence-transformers/all-MiniLM-L6-v2",
)

template = PromptTemplate(
    template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
    input_variables = ['context', 'question']
    )

def process_url(url:str):
    prompt1=PromptTemplate(
        template="Extract the video id from this url {url}.Don't write any extra text just give the id.",
        input_variables=['url'],
        )

    chain=prompt1|model|parser

    Video_id = chain.invoke({'url':url})
    return Video_id.strip()

def format_docs(retrieved_docs):
#   retrieved_docs    = retriever.invoke(prompt)
  context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
  return context_text


def ask_question(question:str,youtube_url):
    video_id=process_url(youtube_url) 
    print(video_id)
    try:
        # If you don’t care which language, this returns the “best” one
        ytt_api=YouTubeTranscriptApi() 
        transcript_list = ytt_api.fetch(video_id)
       
        transcript = " ".join(chunk.text for chunk in transcript_list)
        print(transcript)

    except TranscriptsDisabled:
        print("No captions available for this video.")   

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([transcript])

    vector_store = FAISS.from_documents(chunks, embeddings)

    retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})

    # context_text = format_docs(retriever,prompt)
    parallel_chain = RunnableParallel({
    'context': retriever | RunnableLambda(format_docs),
    'question': RunnablePassthrough()
    })

    main_chain = parallel_chain | template | model | parser

    result=main_chain.invoke(question)
    return result 
    
