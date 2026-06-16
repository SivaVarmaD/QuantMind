from __future__ import annotations

from typing import Iterable

import numpy as np

try:
    from sentence_transformers import (
        SentenceTransformer,
    )

    SENTENCE_TRANSFORMERS_AVAILABLE = (
        True
    )

except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = (
        False
    )


class EmbeddingService:
    """
    Wrapper around sentence-transformers
    for semantic similarity operations.

    Falls back to deterministic hash-based
    embeddings when the dependency is not
    installed, ensuring tests continue to
    function.
    """

    def __init__(
        self,
        model_name: str = (
            "all-MiniLM-L6-v2"
        ),
    ):

        self.model_name = (
            model_name
        )

        self.model = None

        if (
            SENTENCE_TRANSFORMERS_AVAILABLE
        ):

            self.model = (
                SentenceTransformer(
                    model_name,
                )
            )

    def encode(
        self,
        texts: list[str],
    ) -> np.ndarray:
        """
        Generate embeddings for
        a collection of texts.
        """

        if not texts:

            raise ValueError(
                "Texts cannot be empty."
            )

        if self.model is not None:

            embeddings = (
                self.model.encode(
                    texts,
                    convert_to_numpy=True,
                    normalize_embeddings=True,
                )
            )

            return embeddings

        return np.vstack(
            [
                self._fallback_embedding(
                    text,
                )
                for text in texts
            ]
        )

    def similarity(
        self,
        text_a: str,
        text_b: str,
    ) -> float:
        """
        Compute cosine similarity
        between two texts.
        """

        embeddings = self.encode(
            [
                text_a,
                text_b,
            ]
        )

        vector_a = embeddings[0]

        vector_b = embeddings[1]

        denominator = (
            np.linalg.norm(
                vector_a,
            )
            * np.linalg.norm(
                vector_b,
            )
        )

        if denominator == 0:

            return 0.0

        similarity = (
            np.dot(
                vector_a,
                vector_b,
            )
            / denominator
        )

        return round(
            float(similarity),
            4,
        )

    def most_similar(
        self,
        query: str,
        candidates: Iterable[
            str
        ],
        top_k: int = 3,
    ) -> list[
        tuple[str, float]
    ]:
        """
        Retrieve the most semantically
        similar candidate texts.
        """

        candidate_list = list(
            candidates,
        )

        if not candidate_list:

            return []

        query_embedding = (
            self.encode(
                [query],
            )[0]
        )

        candidate_embeddings = (
            self.encode(
                candidate_list,
            )
        )

        scores = []

        for (
            text,
            embedding,
        ) in zip(
            candidate_list,
            candidate_embeddings,
        ):

            denominator = (
                np.linalg.norm(
                    query_embedding,
                )
                * np.linalg.norm(
                    embedding,
                )
            )

            similarity = (
                0.0
                if denominator == 0
                else (
                    np.dot(
                        query_embedding,
                        embedding,
                    )
                    / denominator
                )
            )

            scores.append(
                (
                    text,
                    round(
                        float(
                            similarity,
                        ),
                        4,
                    ),
                )
            )

        scores.sort(
            key=lambda x: x[1],
            reverse=True,
        )

        return scores[
            :top_k
        ]

    @staticmethod
    def _fallback_embedding(
        text: str,
        dimension: int = 128,
    ) -> np.ndarray:
        """
        Deterministic lightweight
        embedding implementation used
        during testing.
        """

        vector = np.zeros(
            dimension,
            dtype=np.float32,
        )

        for token in (
            text.lower()
            .split()
        ):

            index = (
                hash(token)
                % dimension
            )

            vector[
                index
            ] += 1.0

        norm = (
            np.linalg.norm(
                vector,
            )
        )

        if norm > 0:

            vector = (
                vector / norm
            )

        return vector
