#%%
# #SequentialChain
#LMChain
#PromptTemplate
#ChatOpenAI
# %%
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import SequentialChain
from langchain.chains import LLMChain

# %%
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate




import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")   

client = ChatOpenAI(model_name='gpt-5-nano', temperature=0, openai_api_key=api_key)


# 긴문장 -> 요약
# 요약 -> 감정분석
# 감정분석 -> 답변 생성

prompt1 = PromptTemplate.from_template("다음 상품 리뷰를 한 문장으로 요약해줘. {text}")
prompt2 = PromptTemplate.from_template("다음 리뷰를 읽고 0점~10점 사이에서 긍정/부정 점수를 매겨. 숫자만 대답해.\n\n {text}")
prompt3 = PromptTemplate.from_template("다음 리뷰를 읽고 요약해서 고객에게 답장을 작성 \n\n 요약: {summary} ")

# %%
chain1 = LLMChain(llm = client, prompt = prompt1, output_key="summary")
chain2 = LLMChain(llm = client, prompt = prompt2, output_key="score")
chain3 = LLMChain(llm = client, prompt = prompt3, output_key="reply")
# %%
all_chain = SequentialChain(
    chains=[chain1, chain2, chain3],
    input_variables=["text"],
    output_variables=["summary", "score", "reply"]
)
# %%

review = """이 음식은 정말 맛있지만, 배달포장이 아쉬웠습니다."""

result = all_chain.invoke({"text": review})
print(f"Summary: {result['summary']}")
print(f"Score: {result['score']}")
print(f"Reply: {result['reply']}")
# %%
streamlit
tableau
