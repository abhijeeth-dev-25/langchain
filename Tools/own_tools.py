from langchain.tools import tool

@tool
def get_greeting(name: str) -> str:
    """returns a greeting message for the given name"""
    
    return f"Hello {name}!"


result = get_greeting.invoke("abhijeeth")

print(result)