# 1. Reads the retrieval.jsonl.
# 2. Loops through each syllabus section + learning objective.
# 3. Builds a teaching-style prompt.
# 4. Calls the LLM (langchain_openai.ChatOpenAI).
# 5. Saves structured output into generation.jsonl.

import os
import json
from langchain.schema import HumanMessage
from config import(
    RETRIEVAL_FILE,
    GENERATED_FILE,
    llm
    )

def process_entry(entry: dict) -> dict:
    chapter_id = entry["chapter_id"]
    section_id = entry["section_id"]
    
    objectives = entry.get("objectives", [])

    results=[]

    for obj in objectives:
        objective = obj.get("learning_objective", "")
        retrieved = obj.get("retrieved", [])

        prompt = f"""
        You are a teacher creating student-friendly notes for grade 5 students.
        
        Section Objective: {objective}
        
        Retrieved Content:
        {' '.join(retrieved)}

        Task:
        1. Write a simple explanation (3–4 sentences).
        2. Provide 2 examples.
        3. Create 1 practice question.
        4. Keep the english very simple for a grade 5 student.

        Return JSON with keys: notes, examples, practice_question.
        """

        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content if hasattr(response, "content") else str(response)

        try:
            data = json.loads(content)
        except Exception:
            data = {"notes": content.strip(), "examples": [], "practice_question": ""}


        # add metadata
        data.update({
            "chapter_id":chapter_id,
            "section_id":section_id,
            "objective":objective
        })
        
        results.append(data)

    return results


def generation():
    #Load retrieval.jsonl
    with open(RETRIEVAL_FILE, "r") as f:
        entries =[json.loads(line) for line in f]

    
    #Generate notes for each entry
    results = [process_entry(entry) for entry in entries]

    # Save generation.jsonl
    with open(GENERATED_FILE, "w") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    
    print("Generation complete, saved to generation.jsonl")

if __name__ == "__main__":
    generation()
