PYTHONPATH=. & python src/main.py
--- Running graph ---
Initial state: {'question': 'Qué sucede si encuentro a un estudiante fumando en el campus?', 'retries': 0}
--- Running doc_agent_node ---
State: {'question': 'Qué sucede si encuentro a un estudiante fumando en el campus?', 'retries': 0}
--- Starting doc_agent_run ---
Question: Qué sucede si encuentro a un estudiante fumando en el campus?


[1m> Entering new GraphCypherQAChain chain...[0m
Generated Cypher:
[32;1m[1;3mMATCH (f:Falta {nombre: 'Fumando'})-[:SUELE_SER]->(g:Gravedad)-[:RESULTA_EN]->(s:Sancion)-[:ADMITE]->(r:Recurso)-[:RESUELTO_POR]->(o:Organo) RETURN s.nombre AS sancion, r.nombre AS recurso, r.plazo AS plazo, o.nombre AS organoResolutor[0m
Full Context:
[32;1m[1;3m[][0m

[1m> Finished chain.[0m
--- Response ---
Desconozco la respuesta.
--- Ending doc_agent_run ---
doc_agent_result: Desconozco la respuesta.
--- Running qa_agent_node ---
State: {'question': 'Qué sucede si encuentro a un estudiante fumando en el campus?', 'doc_agent_response': 'Desconozco la respuesta.', 'retries': 0}
--- Starting qa_agent_run ---
Question: Qué sucede si encuentro a un estudiante fumando en el campus?
doc_agent_response: Desconozco la respuesta.
evaluation_result_str: ```json
{
  "evaluation": "Fail",
  "feedback": "El documento de respuesta es únicamente \"Desconozco la respuesta.\" No se proporciona ningún contenido que responda a la pregunta, por lo que la respuesta es irrelevante, no proviene de los documentos de USFQ y carece de claridad.",
  "action": "Retry",
  "revised_question": "¿Qué política tiene la USFQ respecto al consumo de tabaco en el campus y qué sucede si se ve a un estudiante fumando?",
  "answer": "Lo siento, pero no dispongo de la información requerida."
}
```
--- Ending qa_agent_run ---
qa_agent_output: ```json
{
  "evaluation": "Fail",
  "feedback": "El documento de respuesta es únicamente \"Desconozco la respuesta.\" No se proporciona ningún contenido que responda a la pregunta, por lo que la respuesta es irrelevante, no proviene de los documentos de USFQ y carece de claridad.",
  "action": "Retry",
  "revised_question": "¿Qué política tiene la USFQ respecto al consumo de tabaco en el campus y qué sucede si se ve a un estudiante fumando?",
  "answer": "Lo siento, pero no dispongo de la información requerida."
}
```
--- Running spv_agent_node ---
State: {'question': 'Qué sucede si encuentro a un estudiante fumando en el campus?', 'doc_agent_response': 'Desconozco la respuesta.', 'qa_agent_response': '```json\n{\n  "evaluation": "Fail",\n  "feedback": "El documento de respuesta es únicamente \\"Desconozco la respuesta.\\" No se proporciona ningún contenido que responda a la pregunta, por lo que la respuesta es irrelevante, no proviene de los documentos de USFQ y carece de claridad.",\n  "action": "Retry",\n  "revised_question": "¿Qué política tiene la USFQ respecto al consumo de tabaco en el campus y qué sucede si se ve a un estudiante fumando?",\n  "answer": "Lo siento, pero no dispongo de la información requerida."\n}\n```', 'retries': 0}
--- Starting spv_agent_run ---
qa_agent_output: ```json
{
  "evaluation": "Fail",
  "feedback": "El documento de respuesta es únicamente \"Desconozco la respuesta.\" No se proporciona ningún contenido que responda a la pregunta, por lo que la respuesta es irrelevante, no proviene de los documentos de USFQ y carece de claridad.",
  "action": "Retry",
  "revised_question": "¿Qué política tiene la USFQ respecto al consumo de tabaco en el campus y qué sucede si se ve a un estudiante fumando?",
  "answer": "Lo siento, pero no dispongo de la información requerida."
}
```
--- Logging failure: JSON_PARSE_ERROR ---
--- Failure logged ---
spv_agent_output: I apologize, but there was an internal error processing your request.
Final state: {'question': 'Qué sucede si encuentro a un estudiante fumando en el campus?', 'doc_agent_response': 'Desconozco la respuesta.', 'qa_agent_response': '```json\n{\n  "evaluation": "Fail",\n  "feedback": "El documento de respuesta es únicamente \\"Desconozco la respuesta.\\" No se proporciona ningún contenido que responda a la pregunta, por lo que la respuesta es irrelevante, no proviene de los documentos de USFQ y carece de claridad.",\n  "action": "Retry",\n  "revised_question": "¿Qué política tiene la USFQ respecto al consumo de tabaco en el campus y qué sucede si se ve a un estudiante fumando?",\n  "answer": "Lo siento, pero no dispongo de la información requerida."\n}\n```', 'spv_agent_response': 'I apologize, but there was an internal error processing your request.', 'retries': 0}
Answer: I apologize, but there was an internal error processing your request.
