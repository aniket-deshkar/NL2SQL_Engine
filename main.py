from database import DatabaseManager
from generator import NL2SQLGenerator
from logger import Logger

def run_pipeline():
    # 1. Setup DB
    db = DatabaseManager()
    db.create_database()
    db.insert_sample_data() 
    
    # 2. Setup Generator
    generator = NL2SQLGenerator(db.get_schema_description())

    print(f"\n Starting NL2SQL Pipeline... Type 'exit' to quit.")
    
    while True:
        q = input("\n Enter your question: ").strip()
        if q.lower() in ["exit", "quit"]:
            print("Exiting...")
            break
        
        if not q:
            continue
        print(f"\n" + "="*50)
        print(f"🔹 User Question: {q}")
        
        try:
            # Step 1: Generate SQL
            sql = generator.generate_sql(q)
            print(f"   [Step 1] Generated SQL: {sql}")
            
            # Step 2: Validate & Execute
            if generator.validate_sql(sql):
                df_result = db.execute_sql(sql)
                # Execute
                df = db.execute_sql(sql)
                print(f"   Rows returned: {len(df)}")
                print(df.head())
                
                # Generate Final Answer
                final_answer = generator.generate_final_answer(q, sql, df)
                print(f"    Answer: {final_answer}")
                
                Logger.log({"query": q, "sql": sql, "status": "Success", "rows": len(df), "answer": final_answer})
            else:
                print("   SQL Validation Failed")
                Logger.log({"query": q, "sql": sql, "status": "Validation Failed"})
                
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_pipeline()