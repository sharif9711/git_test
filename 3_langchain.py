#langchain
#PromptTemplate
#ChatOpenAI
#StrOutputParser

# %%
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = ChatOpenAI(model_name='gpt-5-nano', temperature=0, openai_api_key=api_key)

# %%

template = "이 음식 리뷰 '{review}에 대해 {rate1}점 부터 {rate2}점 사이에 평점을 매겨줘. 단 숫자만 출력해줘"

prompt = PromptTemplate( 
    input_variables=["review","rate1", "rate2"],
    template = template,
    out_parser=StrOutputParser()
)


chain = prompt | client | StrOutputParser()
# %%

for tmp in ["이 음식은 정말 맛있지만, 배달포장이 아쉬웠습니다.","]
reponse = chain.invoke({
    "review": "이 음식은 정말 맛있지만, 배달포장이 아쉬웠습니다.",
    "rate1" : 1,
    "rate2" : 5
})

print(f"Predicted rating : {reponse}")
# %%
