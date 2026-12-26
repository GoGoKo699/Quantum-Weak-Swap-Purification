"""Check the qubit restart barrier with storage between arrivals, using Python 3."""

from fractions import Fraction as Q
from math import isclose, sqrt


def accepted_error(e, u):
    """Sum the output weights of 00, 01, 10 and 11 after the filter."""
    p, q = Q(3, 4), Q(1, 4)
    ground = (1 - e) * p + (1 - e) * q * (1 - u)**2 + e * p * u**2
    excited = e * q + e * p * (1 - u)**2 + (1 - e) * q * u**2
    return ground + excited, excited / (ground + excited)


def gap(e, noise):
    return (1 - noise) * e + noise / 2


def coefficients(e, noise):
    return e - e**2 + noise * (Q(1, 4) - e), Q(1, 4) - e**2


def check_increment():
    """Check a rational grid of strengths, including both endpoint maps."""
    count = 0
    for noise in (Q(0), Q(1, 1000), Q(3, 25), Q(1)):
        for j in range(17):
            u = Q(j, 16)
            previous = 0
            for k in range(17):
                e = Q(k, 16)
                prob, out = accepted_error(e, u)
                a, b = coefficients(e, noise)
                assert 0 < prob <= 1 and previous <= out <= 1
                assert prob * (e - gap(out, noise)) == a*u - b*u**2 - noise*(Q(1, 2)-e)
                previous = out
                count += 1
    print(f"Exact accepted gain and monotonicity checks: {count}")


def floor_and_strength(noise):
    """Enclose the unique small-error root by rational bisection."""
    assert 0 < noise < Q(1, 8)

    def discriminant(e):
        a, b = coefficients(e, noise)
        return a*a - 4*noise*(Q(1, 2)-e)*b

    low, high = Q(0), Q(1, 4)
    assert discriminant(low) < 0 < discriminant(high)
    for _ in range(110):
        mid = (low + high) / 2
        if discriminant(mid) < 0:
            low = mid
        else:
            high = mid
    assert discriminant(low) < 0 <= discriminant(high)
    e = (low + high) / 2
    floor = (e - noise/2) / (1 - noise)
    a, b = coefficients(e, noise)
    strength = a / (2*b)
    assert 0 < floor < e < Q(1, 4) < gap(Q(1, 4), noise)
    assert 0 < strength < Q(1, 2)
    assert abs(strength**2 - noise/(Q(1, 2) + e)) < Q(1, 10**30)
    # Evaluate the last acceptance by basis weights, without a final noisy gap.
    _, out = accepted_error(e, strength)
    assert abs(out - floor) < Q(1, 10**30)
    assert abs(gap(out, noise) - e) < Q(1, 10**30)
    for u in [Q(j, 40) for j in range(41)]:
        assert accepted_error(e, u)[1] >= floor - Q(1, 10**30)
    return float(e), float(floor), float(strength)


def check_approach():
    """Follow a successful path from a noisy seed at fixed tangent strength."""
    for noise in (Q(1, 1000), Q(1, 50), Q(12499, 100000)):
        barrier, floor, strength = floor_and_strength(noise)
        e = gap(0.25, float(noise))
        cost = attempt_cost = survival = 1.0
        for stage in range(1, 2001):
            prob, out = accepted_error(e, strength)
            assert out >= floor - 1e-14
            cost = (cost + 1) / prob
            attempt_cost += survival
            survival *= prob
            next_error = gap(out, float(noise))
            assert barrier - 1e-14 <= next_error <= e + 1e-14
            if out - floor <= 1e-11:
                break
            e = next_error
        else:
            raise AssertionError("Accepted path failed to approach the barrier.")
        assert isclose(cost, attempt_cost / survival, rel_tol=1e-11)
        print(f"noise={float(noise):g}, stages={stage}, immediate error={out:.10f}, "
              f"stored error={next_error:.10f}")


def check_separation():
    """Compare the finite infimum with its leading term for lambda = N^(-3/2)."""
    relative_errors = []
    for k in (1, 2, 3, 4):
        n = 10**(2*k)
        noise = Q(1, 10**(3*k))
        _, floor, _ = floor_and_strength(noise)
        ratio = floor / sqrt(noise / 2)
        relative_errors.append(abs(ratio - 1))
        print(f"N={n}, noise={float(noise):g}, N times restart floor={n*floor:.6f}")
    assert all(a > b for a, b in zip(relative_errors, relative_errors[1:]))
    assert relative_errors[-1] < 1.1e-6


if __name__ == "__main__":
    check_increment()
    check_approach()
    check_separation()
