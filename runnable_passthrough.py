from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough

load_dotenv()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

model = ChatMistralAI(model_name='mistral-large-latest')

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

# Chain 1: Joke generator
joke_gen_chain = prompt1 | model | parser

# Chain 2: Parallel chain
parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),                    # Original joke pass through
    'explanation': prompt2 | model | parser           # Explanation generate karo
})

# Final chain: Pehle joke banao, phir parallel chain run karo
final_chain = joke_gen_chain | parallel_chain

# Run karo
result = final_chain.invoke({'topic': 'football'})

print("Joke:", result['joke'])
print("\nExplanation:", result['explanation'])