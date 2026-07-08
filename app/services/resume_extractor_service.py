from app.prompts.resume_analysis_prompt import RESUME_ANALYSIS_PROMPT
from app.services.llm.groq_service import llm
from app.schemas.candidate_schema import CandidateKnowledge

from langchain_core.prompts import ChatPromptTemplate

class ResumeExtractor:

    def __init__(self):

        structured_llm = llm.with_structured_output(
            CandidateKnowledge
        )

        prompt = ChatPromptTemplate.from_template(
            RESUME_ANALYSIS_PROMPT
        )

        self.chain = prompt | structured_llm

    def extract(self,resume_text: str) -> CandidateKnowledge:
        return self.chain.invoke(
            {
                "resume_text": resume_text
            }
        )
    