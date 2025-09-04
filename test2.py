#%%
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')  # 환경변수 이름 확인! OPENAI_KEY가 아니라 OPENAI_API_KEY로 되어야 할 수 있음. 
                                       # .env를 추가해서... OPENAI_API_KEY="sk-proj-b4...." 이런식으로 되어 있어야 함.

client = OpenAI(api_key=api_key)
model=["gpt-5-nano"]

response = client.chat.completions.create(
    model=model[0],
    messages=[
    {"role": "user", "content": "[다음]에 표현된 감정(긍정, 중립, 부정)을 식별하고 분류해줘. [생성형AI의 기능은 매우 놀랍습니다!!] " },
    {"role": "user", "content": "고양이: 동물 <br> 오렌지: 과일 <br> 토마토: 채소 <br> 비둘기: " }]
  )

response.choices[0].message.content
# %%
from langchain_openai import ChatOpenAI

chat = ChatOpenAI(model_name=model[0], temperature=0, openai_api_key=api_key)

for chunk in chat.stream("9월과 관련된 시를 2단락으로 써줘."):
    print(chunk.content, end="", flush=True)

# %%
from langchain_core.prompts import (
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    ChatPromptTemplate
)

# 시스템 메시지: 모델의 역할 설정
system = SystemMessagePromptTemplate.from_template("당신은 친절한 여행 가이드입니다.")

# 사용자 메시지: 질문 입력
question = HumanMessagePromptTemplate.from_template("서울에서 가볼 만한 곳을 추천해줘.")

# ChatPromptTemplate으로 묶기
chat_prompt = ChatPromptTemplate.from_messages([system, question])

# 메시지 포맷팅
messages = chat_prompt.format_messages()

# 모델 호출
response = llm.invoke(messages)

print(response.content)
# %%

# | 클래스 이름 | 설명 |
# |-------------|------|
# | SystemMessagePromptTemplate | 모델의 역할이나 지시사항을 설정 |
# | HumanMessagePromptTemplate | 사용자 입력을 템플릿화 |
# | AIMessagePromptTemplate | 모델의 응답을 템플릿화 |
# | ChatPromptTemplate | 여러 메시지를 묶어 대화형 프롬프트 생성 |

# 활용팁
# 변수화: {topic}, {name} 등으로 다양한 입력을 처리 가능
# 역할 분리: system/user/assistant 역할을 명확히 하면 더 자연스러운 대화 흐름 생성
# 재사용성: 템플릿을 저장해 여러 상황에 반복 사용 가능
#%%
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate 
from langchain.schema import SystemMessage

chat_template = ChatPromptTemplate.from_messages(
    [
        SystemMessage(
            content="너는 유능한 요리사야."
                    "사용자가 주제를 입력하면, 요리재료를 작성해줘. "
            ),
        HumanMessagePromptTemplate.from_template("주제에 대해 두 문장으로 설명해줘. 주제: {topic}"),
    ]
)
message = chat_template.format_messages(topic="파스타")
for chunk in chat.stream(message):
    print(chunk.content, end="", flush=True)

# %%
