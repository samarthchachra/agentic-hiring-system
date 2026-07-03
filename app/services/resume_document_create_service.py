from app.schemas.candidate_schema import (
    CandidateKnowledge
)

class resumeDocumentCreator:

    @staticmethod
    def create_resume_document(
        candidate: CandidateKnowledge
    ) -> str:
        
        sections=[]
        sections.append(
            f"""
            Candidate Name:
            {candidate.personal_info.name}
            """
            )
        sections.append(
            f"""
            Candidate Summary:
            {candidate.candidate_summary}
            """
        )
        sections.append(
            f"""
            Skills:
            {", ".join(candidate.skills)}
            """
                    )
        project_text = []

        for project in candidate.projects:
            project_text.append(
                f"""
                Project:
                {project.name}

                Description:
                {project.description}

                Technologies:
                {", ".join(project.technologies)}
                """
                            )
        sections.append("\n".join(project_text))

        experience_text = []

        for exp in candidate.work_experience:
            experience_text.append(
                f"""
                Role:
                {exp.role}

                Description:
                {exp.description}

                Technologies:
                {", ".join(exp.technologies)}
                """
                            )

        sections.append("\n".join(experience_text))
        return "\n\n".join(sections)
    
