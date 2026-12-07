from dotenv import load_dotenv
load_dotenv()

from agent import run_agent

def main():
    run_agent(question="What is the price of the keyboard after applying discount?")

if __name__ == "__main__":
    main()