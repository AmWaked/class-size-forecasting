"""Tests for the Milestone 5 branching Markov forecast."""

import numpy as np
import pytest

from models.markov_branching_practice import forecast_branches, forecast_states


EXPECTED_STATES = [
    "CS1","CS2","CS3",
    "CS4","CS6",
    "CS5","CS7",
    "Done CS6","Done CS7",
    "Done Both"
]


# Verifies that forecast values correspond to the correct course labels.
def test_branching_forecast_state_labels():
    assert forecast_states == EXPECTED_STATES


# Verifies that the forecast returns one row per requested semester
# and ten forecast values per row.
@pytest.mark.parametrize("semesters", [1, 4, 12])
def test_branching_forecast_dimensions(semesters):
    result = forecast_branches(semesters)

    assert result.shape == (semesters, 10)


# Verifies the expected calculations for the first two semesters.
def test_branching_forecast_expected_values():
    result = forecast_branches(4)

    expected = np.array(
        [
            [25, 105, 90, 80, 0, 80, 0, 0, 0, 0],
            [6.25, 50.25, 91.5, 104, 48, 84, 68, 0, 0, 0],
        ]
    )

    np.testing.assert_allclose(result[:2], expected)


# Verifies that forecast calculations do not produce
# negative, infinite, or missing enrollment values.
def test_branching_forecast_values_are_valid():
    result = forecast_branches(12)

    assert np.all(np.isfinite(result))
    assert np.all(result >= 0)
    
def test_joint_completion_expected_value():
    result = forecast_branches(3)
    
    expected = 80 * 0.60 * 0.90 * 0.85 * 0.80
    
    np.testing.assert_allclose(result[2, 9], expected)
    
def test_joint_completion_bounds():
    result = forecast_branches(12)
    
    done_cs6 = result[:, 7]
    done_cs7 = result[:, 8]
    done_both = result[:, 9]
    
    assert np.all(done_both >= 0)
    assert np.all(done_both <= done_cs6 +1e-8)
    assert np.all(done_both <= done_cs7 +1e-8)
    
def test_joint_completion_is_cumulative():
    result = forecast_branches(12)
    
    done_both = result[:, 9]
    
    assert np.all(np.diff(done_both )>= -1e-8)
    
def test_joint_completion_with_blocked_branch():
    rates = {
        "CS1": 0.75,
        "CS2": 0.70,
        "CS3": 0.80,
        "CS4": 0.60,
        "CS5": 0.85,
        "CS6": 0.0,
        "CS7": 0.80,
    }
    result = forecast_branches(12, pass_rates=rates)
    
    np.testing.assert_allclose(result[:, 9], 0)
   

def test_joint_completion_with_perfect_pass_rates():
    rates = {
        course: 1.0
        for course in [
            "CS1", "CS2","CS3","CS4",
            "CS5", "CS6", "CS7"
        ]    
    }
    result = forecast_branches(
        3, 
        pass_rates=rates,
        initial_students=[0, 0, 100, 0]
    )
    
    np.testing.assert_allclose(result[:, 9], [0, 0, 100])  
    