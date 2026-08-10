import math

from similarity.similarity_engine import SimilarityEngine


class CosineSimilarityEngine(
    SimilarityEngine
):

    def similarity(

        self,

        vector_a,

        vector_b,

    ):

        if not vector_a:

            raise ValueError(
                "Vector A cannot be empty."
            )

        if not vector_b:

            raise ValueError(
                "Vector B cannot be empty."
            )

        if len(vector_a) != len(vector_b):

            raise ValueError(
                "Vector dimensions differ."
            )

        dot_product = sum(

            a * b

            for a, b in zip(

                vector_a,

                vector_b,

            )

        )

        magnitude_a = math.sqrt(

            sum(

                x * x

                for x in vector_a

            )

        )

        magnitude_b = math.sqrt(

            sum(

                x * x

                for x in vector_b

            )

        )

        if magnitude_a == 0:

            raise ValueError(
                "Vector A has zero magnitude."
            )

        if magnitude_b == 0:

            raise ValueError(
                "Vector B has zero magnitude."
            )

        return (

            dot_product

            /

            (

                magnitude_a

                *

                magnitude_b

            )

        )