from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config import MODEL_NAME, GOOGLE_API_KEY
import pandas as pd

class NL2SQLGenerator:
    def __init__(self, schema_description: str):
        self.schema_description = schema_description
        self.llm = ChatGoogleGenerativeAI(
            model=MODEL_NAME,
            google_api_key=GOOGLE_API_KEY,
            temperature=0
        )

    def validate_sql(self, sql_query: str) -> bool:
        sql_upper = sql_query.strip().upper()
        if not sql_upper.startswith("SELECT"):
            return False
        dangerous = ["DROP", "TRUNCATE", "DELETE", "INSERT", "UPDATE", "ALTER"]
        if any(k in sql_upper for k in dangerous):
            return False
        return True

    def generate_sql(self, query_text: str) -> str:
        """Step 1: NL -> SQL"""
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        template = """You are an SQL expert.
        Schema: {schema}
        Current Date: {date}
        
        Task: Convert natural language to valid SQLite SQL.
        Rules:
        1. Output ONLY the raw SQL string. No markdown.
        2. Ensure column names exist in the schema.
        
        Query: "{query}"
        """
        
        prompt = PromptTemplate(template=template, input_variables=["schema", "query", "date"])
        chain = prompt | self.llm | StrOutputParser()
        
        response = chain.invoke({
            "schema": self.schema_description, 
            "query": query_text,
            "date": current_date 
        })
        return response.replace("```sql", "").replace("```", "").strip()

    def generate_final_answer(self, user_query: str, sql_query: str, df: pd.DataFrame) -> str:
        """Step 3: (Query + Data) -> Natural Language Answer"""
        
        # Convert DataFrame to a string format (CSV-like) for the LLM to read
        data_string = df.to_string(index=False)
        
        # Limit data size if it's too huge (optional safety)
        if len(data_string) > 10000: 
            data_string = data_string[:10000] + "...(truncated)"

        template = """You are a helpful data assistant.
        
        User Question: "{query}"
        
        Underlying SQL Query Used: "{sql}"
        
        Data Retrieved from Database:
        {data}
        
        Task:
        Based strictly on the 'Data Retrieved', answer the user's question in natural language.
        If the data is empty, say "I couldn't find any records matching your request."
        Do not mention the SQL query in your final answer unless asked.
        """
        
        prompt = PromptTemplate(template=template, input_variables=["query", "sql", "data"])
        chain = prompt | self.llm | StrOutputParser()
        
        response = chain.invoke({
            "query": user_query,
            "sql": sql_query,
            "data": data_string
        })
        
        return response