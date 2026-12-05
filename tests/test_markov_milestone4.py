"""Tests for the Milestone 4 configurable branching Markov forecast."""

import numpy as np
import pytest

from models.markov_branching_practice import (
    forecast_branches,
    default_pass_rates,
    build_original_matrix,
    build_branch1_matrix,
    build_branch2_matrix,
)


# Verifies that default values reproduce the Milestone 3 forecast.
def test_milestone4_defaults_match_previous_forecast():
    result = forecast_branches(4)

    expected = np.array([
        [25, 105, 90, 80, 0, 80, 0, 0, 0],
        [6.25, 50.25, 91.5, 104, 48, 84, 68, 0, 0],
    ])

    np.testing.assert_allclose(result[:2], expected)


# Verifies calculations using custom passing rates and enrollment.
def test_milestone4_custom_inputs():
    custom_rates = default_pass_rates.copy()
    custom_rates["CS1"] = 0.90

    result = forecast_branches(
        4,
        pass_rates=custom_rates,
        initial_students=[150, 80, 50, 0],
    )

    expected = np.array([
        [15, 159, 66, 40, 0, 40, 0, 0, 0],
        [1.5, 61.2, 124.5, 68.8, 24, 58.8, 34, 0, 0],
    ])

    assert result.shape == (4, 9)
    np.testing.assert_allclose(result[:2], expected)


# Verifies that transition matrices reflect custom passing rates.
def test_dynamic_transition_matrices_use_custom_rates():
    custom_rates = default_pass_rates.copy()
    custom_rates["CS1"] = 0.90
    custom_rates["CS4"] = 0.50
    custom_rates["CS5"] = 0.70

    original = build_original_matrix(custom_rates)
    branch1 = build_branch1_matrix(custom_rates)
    branch2 = build_branch2_matrix(custom_rates)

    assert original[0, 0] == pytest.approx(0.10)
    assert original[0, 1] == pytest.approx(0.90)

    assert branch1[0, 0] == pytest.approx(0.50)
    assert branch1[0, 1] == pytest.approx(0.50)

    assert branch2[0, 0] == pytest.approx(0.30)
    assert branch2[0, 1] == pytest.approx(0.70)

    # Verify that each matrix row sums to one.
    for matrix in [original, branch1, branch2]:
        np.testing.assert_allclose(matrix.sum(axis=1), 1.0)


# Verifies that passing rates outside the valid range are rejected.
@pytest.mark.parametrize("bad_rate", [-0.01, 1.01])
def test_invalid_passing_rates_are_rejected(bad_rate):
    custom_rates = default_pass_rates.copy()
    custom_rates["CS1"] = bad_rate

    with pytest.raises(ValueError, match="CS1"):
        forecast_branches(4, pass_rates=custom_rates)


# Verifies that missing course passing rates are rejected.
def test_missing_passing_rate_is_rejected():
    custom_rates = default_pass_rates.copy()
    del custom_rates["CS4"]

    with pytest.raises(ValueError, match="CS4"):
        forecast_branches(4, pass_rates=custom_rates)


# Verifies that invalid starting enrollment is rejected.
@pytest.mark.parametrize(
    "students",
    [
        [-1, 100, 100, 0],
        [100, 100, 100],
        [100, 100, 100, 1],
    ],
)
def test_invalid_starting_enrollment_is_rejected(students):
    with pytest.raises(ValueError):
        forecast_branches(4, initial_students=students)


# Verifies that invalid semester counts are rejected.
@pytest.mark.parametrize("semesters", [0, 1.5])
def test_invalid_semester_values_are_rejected(semesters):
    with pytest.raises(ValueError):
        forecast_branches(semesters)