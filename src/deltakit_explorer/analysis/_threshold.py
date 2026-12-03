# (c) Copyright Riverlane 2020-2026. All rights reserved.
from dataclasses import dataclass


@dataclass
class ThresholdData:
    """Container for threshold estimation plotting data.

    Usually built from a :class:`~deltakit_explorer.analysis.threshold.ThresholdEstimator`
    after a search::

        ThresholdData(
            history_data=estimator.get_search_history(),
            crossing_points=estimator.estimate_crossing_points(pairs),
            crossing_errors=estimator.get_crossing_uncertainties(),
        )

    Attributes:
        history_data: Mapping from code distance to a tuple
            ``(p_vals, lep_vals, lep_errors)``, where each list has one entry
            per simulated point, sorted by ``p``:

            * ``p_vals``: physical error rates the search simulated.
            * ``lep_vals``: logical error probability for the whole memory
              experiment (``d`` rounds), not per round.
            * ``lep_errors``: one-standard-deviation binomial error,
        crossing_points: Mapping from each ``(d_low, d_high)`` pair to the
            physical error rate at which their LEP curves cross.
        crossing_errors: Optional mapping from each ``(d_low, d_high)`` pair to
            half the width of its final bisection bracket, drawn as a
            horizontal error bar on the crossing marker.
    """

    history_data: dict[int, tuple[list[float], list[float], list[float]]]
    crossing_points: dict[tuple[int, int], float]
    crossing_errors: dict[tuple[int, int], float] | None = None
