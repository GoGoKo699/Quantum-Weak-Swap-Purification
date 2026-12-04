"""Check the finite renewal calculations for the three signal regimes."""

import math
from fractions import Fraction


def exact_step(error, signal, raw_error, strength):
    """Return the rejection probability and accepted improvement in error."""
    rejection = 2 * strength * (1 - strength) * (raw_error + signal * error)
    interference = 2 * (1 - error) * signal * error
    replacement = raw_error - error
    gain = strength * ((1 - strength) * interference - strength * replacement)
    return rejection, gain / (1 - rejection)


def evaluate_schedule(dimension, signal, targets, requested_strength):
    """Evaluate target crossings and compare the two ways to count copies."""
    raw_error = (1 - signal) * (1 - 1 / dimension)
    error = raw_error
    survival = 1.0
    attempt_cost = 1.0
    renewal_cost = 1.0
    results = []
    for target in targets:
        while error > target:
            interference = 2 * (1 - error) * signal * error
            gain_scale = interference / (interference + raw_error - error)
            strength = requested_strength(error, raw_error, gain_scale)
            rejection, gain = exact_step(error, signal, raw_error, strength)
            assert 0 < strength <= 0.5
            assert 0 < gain < error
            assert 0 < rejection < 1
            success = 1 - rejection
            renewal_cost = (renewal_cost + 1) / success
            attempt_cost += survival
            survival *= success
            error -= gain
        assert math.isclose(renewal_cost, attempt_cost / survival, rel_tol=1e-9)
        results.append((error, renewal_cost))
    return results


def check_uniform_local_terms():
    """Compare the leading gain and failure terms against exact rationals."""
    error = Fraction(1, 10**7)
    for dimension in (2, 5, 17):
        for signal in (Fraction(1, 5), Fraction(1, 3), Fraction(2, 3)):
            raw_error = (1 - signal) * (1 - Fraction(1, dimension))
            for fraction_of_limit in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
                relative_strength = 2 * signal / raw_error * fraction_of_limit
                strength = error * relative_strength
                rejection, gain = exact_step(error, signal, raw_error, strength)
                failure_coefficient = 2 * raw_error
                gain_coefficient = 2 * signal - raw_error * relative_strength
                assert abs(rejection / strength - failure_coefficient) < 20 * error
                assert abs(gain / (error * strength) - gain_coefficient) < 20 * error


def check_critical_comparison():
    """Check the asymptotic upper comparison for the critical schedule."""
    for dimension in (2, 5, 17):
        signal = (dimension - 1) / (2 * dimension - 1)
        raw_error = signal
        log_error_ratio = 100.0
        error = raw_error * math.exp(-log_error_ratio)
        comparison_scale = 4 + log_error_ratio
        strength = 2 * error / comparison_scale
        rejection, gain = exact_step(error, signal, raw_error, strength)
        delta_log_error = -math.log1p(-gain / error)
        log_multiplier = -delta_log_error - math.log1p(-rejection)
        growth = 2 * comparison_scale * delta_log_error + delta_log_error**2
        cost_multiplier = comparison_scale**2 * math.expm1(log_multiplier)
        comparison_coefficient = (growth - cost_multiplier) / error
        assert math.isclose(comparison_coefficient, 4 * signal, rel_tol=0.025)


def check_renewal_targets():
    targets = (0.01, 0.001, 0.0001)
    higher = evaluate_schedule(
        2, 0.5, targets, lambda error, raw_error, gain_scale: 0.25 * gain_scale
    )
    higher_scaled = [error * copies for error, copies in higher]
    assert higher_scaled[0] < higher_scaled[1] < higher_scaled[2] < 4
    assert math.isclose(higher_scaled[-1], 4, rel_tol=0.06)

    critical = evaluate_schedule(
        2,
        1 / 3,
        targets,
        lambda error, raw_error, gain_scale: min(
            2 * error / (4 + math.log(raw_error / error)), gain_scale / 2
        ),
    )
    critical_scaled = [error * copies / math.log(1 / error)**2 for error, copies in critical]
    assert 0.75 < critical_scaled[2] < critical_scaled[1] < critical_scaled[0]
    assert 1.25 < critical_scaled[-1] < 1.27

    lower = evaluate_schedule(
        2,
        0.2,
        (0.01, 0.003, 0.0006),
        lambda error, raw_error, gain_scale: min(
            0.7 * error * math.sqrt(error / raw_error), gain_scale / 2
        ),
    )
    lower_scaled = [error**2 * copies for error, copies in lower]
    assert 100 < lower_scaled[-1] < 120
    print("Above threshold, error times expected copies:", higher_scaled)
    print("At threshold, error times expected copies divided by log squared:", critical_scaled)
    print("Below threshold, error squared times expected copies:", lower_scaled)


if __name__ == "__main__":
    check_uniform_local_terms()
    check_critical_comparison()
    check_renewal_targets()
    print("Signal threshold finite checks passed")
