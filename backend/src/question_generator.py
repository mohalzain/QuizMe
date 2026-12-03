import json
from llm_validation import Questions


async def get_question(LLM, system_prompt:str, topic: str) -> tuple:
    try:
        response = await LLM.responses.parse(
            model= "gpt-6-luna",
            # i had to up the temp cuz it was repeating the same stuff (too predictable)
            input=[
                {
                    "role":"system",
                    "content":system_prompt
                },
                {
                    "role":"user",
                    "content":f"{topic}"
                }
            ],text_format=Questions)
        data = response.output_parsed
        print('-----'*5)
        print(f'immeditae response for analysis {data}\n')
        print(data.questions[0].question)
        print(data.questions[0].answers)
        print(data.questions[0].correct)
        print('-----'*5)
    except Exception as e:
        print(e)
        data = 'AN ERROR OCCURED'
        return 'failed',data
    
    return 'success',data