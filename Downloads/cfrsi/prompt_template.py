from langchain_core.prompts import PromptTemplate

#template
template = PromptTemplate(
    template = """
Please Summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style : {style_input}
Explanation Length: {length_input}

1. Mathematical Details:
-Include relevent mathematical equations if present in the paper.
-Explain the mathematical concepts using simple, intuitive code snippetswhere applicable.
2. Analogies:
-Use relatable analogies to simplify complex ideas.
if certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.
Ensure the summery is clear, accurate, and aligned with the provided style and length.
""",
input_variables = ['paper_input','style_input','length_input'],
validate_template = True
)
template.save('template.json')