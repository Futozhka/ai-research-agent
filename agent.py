import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent

load_dotenv()

# Инструмент поиска — агент будет его вызывать сам
search_tool = TavilySearchResults(
    max_results=5,
    api_key=os.getenv("TAVILY_API_KEY")
)

# LLM который будет думать и решать когда искать
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.3
)

# Создаём агента — LangGraph сам строит граф с циклом
agent = create_react_agent(
    model=llm,
    tools=[search_tool]
)

def run_research(topic: str) -> str:
    """
    Запускает агента с темой исследования.
    Агент сам решает сколько раз искать.
    """
    prompt = f"""Ты исследователь. Твоя задача — изучить тему и написать структурированный отчёт.

Тема: {topic}

Инструкции:
1. Сделай 2-3 поисковых запроса по разным аспектам темы
2. Проанализируй найденную информацию
3. Напиши отчёт в формате:

## Тема: {topic}

### Краткое резюме
(3-4 предложения о главном)

### Ключевые факты
(5-7 важных фактов с деталями)

### Тренды и перспективы
(что происходит сейчас и что ожидается)

### Источники
(перечисли сайты откуда взял информацию)

Пиши на русском языке."""

    result = agent.invoke({
        "messages": [{"role": "user", "content": prompt}]
    })

    # Берём последнее сообщение — это финальный отчёт
    final_message = result["messages"][-1]
    return final_message.content