from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain.schema.runnable import RunnableSequence

load_dotenv()

# define model 
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-9b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)


# prompt (component1)
prompt=PromptTemplate(
    template='Write a joke about topic {topic}',
    input_variables=['topic']
)

# parser(for str convert) component2
parser=StrOutputParser()


# pipeline (connector)
chain=RunnableSequence(prompt,model,parser)

print(chain.invoke({'topic':'AI'}))