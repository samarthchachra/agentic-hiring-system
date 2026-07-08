from langchain_core.prompts import ChatPromptTemplate

from app.prompts.job_create_prompt import JOB_GENERATION_PROMPT
from app.schemas.job_schema import GeneratedJob
from app.services.llm.gemini_service import llm

class JobAgent:
    def run(self,role:str,seniority_level:str) -> GeneratedJob:
        structure_llm = llm.with_structured_output(GeneratedJob)
        prompt = ChatPromptTemplate.from_template(JOB_GENERATION_PROMPT)

        chain = prompt | structure_llm
        result = chain.invoke(
            {
                'role':role,
                'seniority_level':seniority_level
            }
        )

        return result