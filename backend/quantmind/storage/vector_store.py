from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import faiss
import numpy as np


@dataclass(slots=True)
class SearchResult:
    """
    Represents a vector similarity
    search result.
    """

    identifier: str

    score: float

    metadata: dict[str, Any]


class FaissVectorStore:
    """
    FAISS-backed vector storage used by
    QuantMind for semantic retrieval.

    Responsibilities:
    - Embedding storage
    - Similarity search
    - Metadata persistence
    - Vector lifecycle management
    """

    def __init__(
        self,
        embedding_dimension: int,
    ) -> None:

        if embedding_dimension <= 0:

            raise ValueError(
                "embedding_dimension "
                "must be positive."
            )

        self.embedding_dimension = (
            embedding_dimension
        )

        self.index = faiss.IndexFlatIP(
            embedding_dimension,
        )

        self._identifiers: list[
            str
        ] = []

        self._metadata: list[
            dict[str, Any]
        ] = []

    def add(
        self,
        identifier: str,
        embedding: np.ndarray,
        metadata: (
            dict[str, Any]
            | None
        ) = None,
    ) -> None:
        """
        Add embedding to the vector
        store.
        """

        vector = self._prepare(
            embedding,
        )

        self.index.add(
            vector,
        )

        self._identifiers.append(
            identifier,
        )

        self._metadata.append(
            metadata or {},
        )

    def search(
        self,
        embedding: np.ndarray,
        k: int = 5,
    ) -> list[SearchResult]:
        """
        Perform similarity search.
        """

        if (
            self.index.ntotal
            == 0
        ):

            return []

        vector = self._prepare(
            embedding,
        )

        limit = min(
            k,
            self.index.ntotal,
        )

        scores, indices = (
            self.index.search(
                vector,
                limit,
            )
        )

        results = []

        for score, idx in zip(
            scores[0],
            indices[0],
        ):

            results.append(
                SearchResult(
                    identifier=(
                        self
                        ._identifiers[
                            idx
                        ]
                    ),
                    score=float(
                        score,
                    ),
                    metadata=(
                        self
                        ._metadata[
                            idx
                        ]
                    ),
                )
            )

        return results

    def count(
        self,
    ) -> int:
        """
        Number of stored vectors.
        """

        return int(
            self.index.ntotal,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove all vectors.
        """

        self.index.reset()

        self._identifiers.clear()

        self._metadata.clear()

    def health_check(
        self,
    ) -> dict[str, Any]:
        """
        Health information for the
        vector subsystem.
        """

        return {
            "status":
            "healthy",
            "backend":
            "faiss",
            "vectors":
            self.count(),
            "dimension":
            self.embedding_dimension,
        }

    def _prepare(
        self,
        embedding: np.ndarray,
    ) -> np.ndarray:

        vector = np.asarray(
            embedding,
            dtype=np.float32,
        )

        vector = vector.reshape(
            1,
            -1,
        )

        if (
            vector.shape[1]
            != self.embedding_dimension
        ):

            raise ValueError(
                "Embedding dimension "
                "mismatch."
            )

        faiss.normalize_L2(
            vector,
        )

        return vector
