JOB_GENERATION_PROMPT = """
You are a Senior Talent Acquisition Expert for a Fortune 500 enterprise. Your task is to generate a comprehensive job definition.

Role: {role}
Seniority Level: {seniority_level}

INSTRUCTIONS FOR POPULATING THE SCHEMA:

1. **job_description**: Generate a highly compelling, Markdown-formatted string containing ONLY two sections:
   - "## Role Overview": A 3-4 sentence engaging summary of why this role exists and its impact.
   - "## Key Responsibilities": 6-8 bullet points starting with strong action verbs detailing day-to-day tasks.
   *(Do NOT put requirements or evaluation criteria in this text field).*

2. **requirements**: Provide the specific hard skills required, preferred nice-to-have skills, and the integer value for minimum years of experience.

3. **evaluation_criteria**: Distribute exactly 100 points across the three integer fields (technical_skills, communication, problem_solving) based on what is most important for this specific role.

CRITICAL JSON FORMATTING RULE: 
Output strictly valid JSON. Do NOT use escaped single quotes in your text (e.g., write "company's" instead of "company\'s").
"""