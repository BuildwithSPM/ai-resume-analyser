from abc import ABC
from abc import abstractmethod

from models.candidate_metadata import CandidateMetadata


class MetadataStore(ABC):

    @abstractmethod
    def save(
        self,
        metadata: CandidateMetadata,
    ):
        ...

    @abstractmethod
    def load(
        self,
        candidate_id: str,
    ) -> CandidateMetadata | None:
        ...

    @abstractmethod
    def delete(
        self,
        candidate_id: str,
    ):
        ...

    @abstractmethod
    def exists(
        self,
        candidate_id: str,
    ) -> bool:
        ...