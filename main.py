import sys
from dotenv import load_dotenv
load_dotenv()

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py [openai|groq]")
        sys.exit(1)

    mode = sys.argv[1].lower()



    if mode == "openai":
        from pipelines.run_openai_pipeline import run_openai_pipeline
        run_openai_pipeline()

    elif mode == "groq":
        from pipelines.run_groq_pipeline import run_groq_pipeline
        run_groq_pipeline(limit=None) # Groq can handle all 25 at once!

    else:
        print("Invalid option. Use:  openai or groq")

if __name__ == "__main__":
    main()