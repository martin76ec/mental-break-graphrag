# Code Rules

1. Try to use early returns
2. Always try to use the less amount of if else
3. Try to make the functions small
4. If needed use decorators
5. Avoid using `try-except` blocks within functions. Exception handling will be centralized.
6. Environment variable validation should be centralized in the environment provider (e.g., `src/constants/env.py`) and not repeated in other modules.
7. Avoid comments
8. For models and connection settings search inside src/providers/envs.py
9. Always cache llm responses
10. consider that every run should be done using the make script run which executes main.py

# Stack aim

1. Langchain 
2. Ollama
