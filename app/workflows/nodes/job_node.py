from app.agents.job_agent import JobAgent
from app.services.vector.vector_service import VectorService
from app.repositories.job_repository import JobRepository
from app.database.dependencies import get_db
job_agent = JobAgent()
repo = JobRepository()

def job_node(state):
    role=state['job_data']['title']
    seniority_level = state['job_data']['seniority_level']
    generated_job= job_agent.run(role,seniority_level)
    state['generated_job'] = generated_job.model_dump()
    return state

def embedding_node(state):
    generated_job = state['generated_job']
    embedding_text = generated_job['job_description']
    embedding_id = VectorService.store_job_vector(
        job_desc=embedding_text,
        metadata={
            'title':generated_job['title']
        }
    )
    state['embedding_id'] = embedding_id
    return state

def persistance_node(state):
    db = next(get_db())
    generated_job = state["generated_job"]
    job = repo.create_job(
        db=db,
        job_data={
            "title": generated_job["title"],
            "department": state["job_data"]["department"],
            "location": state["job_data"]["location"],
            "employment_type": state["job_data"]["employment_type"],
            "job_description": generated_job["job_description"],
            "requirements_json": generated_job["requirements"],
            "evaluation_criteria_json": generated_job[
                "evaluation_criteria"
            ],
            "embedding_id": state["embedding_id"],
        },
    )
    state["job_id"] = job.id
    return state

        


