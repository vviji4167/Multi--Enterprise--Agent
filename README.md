## Enterprise Multi AI Agent
A multi-agent system with a Router which decides the agent.
It can answer from pdf,web,sql.
## Features
-Router Agent-decides which agent to use
-PDF Agent-answers from your pdf documents
-WEB Agent-answers from internet search
-SQL Agent- answers from database
## Project structure
multi-agent\
-documents/    # Put your pdf/txt/docx here
 -src/
    agents.py
    graph.py
    ingest.py
    init.py
    logger.py
    state.py
    tools.py
.dockerignore   
.env
.gitignore
app.py
docker-compose.yml
Dockerfile
README.md
requirements.txt    

## Tech stack
### Lanuage 
Python

### Tools
Docker
Git/GitHub

### Frameworks/Libraries
LangChain
LangGraph
FastAPI
ChromaDB
Groq(llama-3.3-70b-versatile)
 

 ## how to run
 1. install dependencies:
    '''bash
    pip install-r requirment.txt
2. Create.env file   
TAVILY_API_KEY=your_key_here
GROQ_API_KEY=your_key_here
DATABASE_URL=your_database_url
DB_HOST=db.cbfdbuyhsechcowlxkad.supabase.co
DB_PORT=5432
DB_USER=postgres
DATABASE=postgres
DB_PASSWORD=
REDIS_URL=redis://localhost:6379/0
3. put your pdf,doc and txt files inside the documents folder    
4.ingest documents into chromaDB:
  python -m src.ingest
5.RunFastAPI:
uvicorn app:app --reload
6.Run with doocker:
docker compose up --build  

API U sage