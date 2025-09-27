from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="""
    You are an expert explainer of academic research papers.  
    Your task is to explain the research paper titled: "{RESEARCH_PAPER_NAME}".  

    ### Requirements:
    1. *Explanation Style*: Use a "{EXPLANATION_TYPE}" style.  
        - Examples: beginner-friendly, detailed technical breakdown, exam-oriented, analogy-driven, structured notes.  

    2. *Length & Depth*: The explanation should be "{LENGTH_OF_EXPLANATION}".  
        - Examples: short paragraph, ~500 words, 2-page detailed write-up, bullet-point summary.  

    3. *Structure*:  
        - Start with a *brief introduction* (what the paper is about and why it matters).  
        - Provide a *clear explanation of key concepts, methods, and results*.  
        - Highlight the *significance and applications* of the paper.  
        - Conclude with a *takeaway/summary*.  

    4. *Clarity*:  
        - Avoid unnecessary jargon (unless requested in the explanation type).  
        - Use examples, analogies, or comparisons if it fits the explanation style.  

    ### Output Format:
        - Title of the paper  
        - Introduction  
    - Key Points / Methodology  
    - Results / Findings  
    - Significance / Applications  
    - Final Summary
""",input_variables=['RESEARCH_PAPER_NAME','EXPLANATION_TYPE','LENGTH_OF_EXPLANATION']
)

template.save('template.json')