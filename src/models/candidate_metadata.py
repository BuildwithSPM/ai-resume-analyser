from dataclasses import dataclass


@dataclass(frozen=True)
class CandidateMetadata:

    candidate_id: str

    full_name: str

    email: str

    phone: str

    total_experience: float

    current_company: str

    current_role: str

    location: str

    skills: list[str]

    resume_path: str