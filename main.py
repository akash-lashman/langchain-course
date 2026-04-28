from dotenv import load_dotenv
from langchain.core.prompts import PromptTemplate
from langhchain_openai import ChatOpenAI

# importing the load_dotenv function from the dotenv library
# to load environment variables from a .env file
load_dotenv()


def main():
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
