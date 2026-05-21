# AI Research Agent

AI агент для автоматического исследования любой темы.

## Что делает
- Принимает тему от пользователя
- Самостоятельно делает 2-3 поисковых запроса через Tavily
- Анализирует найденную информацию
- Генерирует структурированный отчёт с источниками

## Стек
- Python 3.12
- LangGraph (ReAct agent)
- LangChain
- OpenAI GPT-4o-mini
- Tavily Search API
- FastAPI

## Архитектура
User → FastAPI → LangGraph Agent → Tavily Search (2-3 раза)
↓
User ← FastAPI ← Structured Report ← GPT-4o-mini
## Запуск

1. Клонируй репозиторий
2. Создай `.env`:
OPENAI_API_KEY=твой_ключ
TAVILY_API_KEY=твой_ключ
3. Установи зависимости:
```bash
   pip install -r requirements.txt
```
4. Запусти:
```bash
   uvicorn main:app --reload
```
5. Открой `http://127.0.0.1:8000`