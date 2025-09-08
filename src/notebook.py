import json
from config import(
    GENERATED_FILE,
    STUDENT_NOTEBOOK_FILE
)

def save_to_text(file_in=GENERATED_FILE, file_out=STUDENT_NOTEBOOK_FILE):
    with open(file_in, "r") as f_in, open(file_out, "w") as f_out:
        for line in f_in:
            data = json.loads(line)

            # If line is a list of entries, loop through them
            if isinstance(data, list):
                entries = data
            else:
                entries = [data]

            for entry in entries:
                chapter = entry.get("chapter_id", "Unknown Chapter").replace("_", " ").title()
                section = entry.get("section_id", "Unknown Section")
                objective = entry.get("objective", "")

                # Clean notes: unwrap JSON code blocks if present
                notes = entry.get("notes", "")
                examples = entry.get("examples", [])
                question = entry.get("practice_question", "")

                if isinstance(notes, str) and notes.strip().startswith("```"):
                    raw = notes.strip("` \n")
                    raw = raw.replace("json", "", 1).strip()
                    try:
                        notes_json = json.loads(raw)
                        notes = notes_json.get("notes", notes)
                        examples = notes_json.get("examples", examples)
                        question = notes_json.get("practice_question", question)
                    except Exception:
                        pass

                # Ensure examples is a list
                if isinstance(examples, str):
                    examples = [examples]
                elif not isinstance(examples, list):
                    examples = []

                # Write nicely to text file
                f_out.write(f"### Chapter: {chapter}\n")
                f_out.write(f"Section: {section}\n")
                f_out.write(f"Objective: {objective}\n\n")
                f_out.write(f"Notes:\n{notes}\n\n")
                
                if examples:
                    f_out.write("Examples:\n")
                    for ex in examples:
                        f_out.write(f"- {ex}\n")
                    f_out.write("\n")

                if question:
                    f_out.write(f"Practice Question: {question}\n\n")
                
                f_out.write("="*50 + "\n\n")
    
    print(f"Student notebook saved to {file_out}")

if __name__ == "__main__":
    save_to_text()
