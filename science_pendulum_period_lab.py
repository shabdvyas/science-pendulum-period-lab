"""Pendulum period lab: T = 2*pi*sqrt(L/g)."""
import math, random

GRAVITY = {"Moon":1.62, "Mars":3.71, "Earth":9.81, "Venus":8.87,
           "Jupiter":24.79, "Mercury":3.70, "Titan":1.35}

def period(length_m, g=9.81):
    return 2 * math.pi * math.sqrt(length_m / g)

def frequency(length_m, g=9.81):
    return 1 / period(length_m, g)

def length_for_period(target_period, g=9.81):
    return g * (target_period / (2 * math.pi)) ** 2

def small_angle_error(angle_deg):
    """Percent error of small-angle approx vs series correction."""
    theta = math.radians(angle_deg)
    correction = 1 + theta**2/16 + 11*theta**4/3072
    return round((correction - 1) * 100, 3)

def corrected_period(length_m, angle_deg, g=9.81):
    theta = math.radians(angle_deg)
    return period(length_m, g) * (1 + theta**2/16 + 11*theta**4/3072)

def energy_profile(length_m, mass_kg, angle_deg, g=9.81, steps=8):
    """Potential/kinetic split through one quarter swing."""
    theta_max = math.radians(angle_deg)
    height_max = length_m * (1 - math.cos(theta_max))
    total = mass_kg * g * height_max
    rows = []
    for i in range(steps + 1):
        theta = theta_max * (1 - i/steps)
        height = length_m * (1 - math.cos(theta))
        pe = mass_kg * g * height
        ke = total - pe
        speed = math.sqrt(2 * ke / mass_kg) if mass_kg else 0
        rows.append((round(math.degrees(theta),1), round(pe,3), round(ke,3), round(speed,2)))
    return rows, round(total, 3)

def measure_period(length_m, swings=10, rng=None, g=9.81):
    true_total = period(length_m, g) * swings
    error = rng.gauss(0, 0.15) if rng else 0
    measured_total = true_total + error
    return round(measured_total, 2), round(measured_total / swings, 3)

def main():
    print("=== period vs length on Earth ===")
    print(f"  {'length m':>9} {'period s':>9} {'freq Hz':>8} {'swings/min':>10}")
    for length in [0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 4.0]:
        t = period(length)
        print(f"  {length:9} {t:9.3f} {frequency(length):8.3f} {60/t:10.1f}")
    print("\nquadrupling length only doubles period (square-root law):")
    print(f"  L=0.25m T={period(0.25):.3f}s | L=1.0m T={period(1.0):.3f}s")
    print("\n=== 1-metre pendulum across the solar system ===")
    for planet, g in sorted(GRAVITY.items(), key=lambda kv: kv[1]):
        print(f"  {planet:8} g={g:6} m/s^2  T={period(1.0, g):.3f}s")
    print("\n=== design a clock ===")
    for target in [1.0, 2.0]:
        print(f"  period {target}s needs length {length_for_period(target):.3f} m on Earth")
    print("  (the classic seconds pendulum is about 0.994 m)")
    print("\n=== amplitude correction ===")
    for angle in [5, 10, 20, 40, 60]:
        print(f"  release {angle:2} deg: small-angle error {small_angle_error(angle)}% "
              f"T={corrected_period(1.0, angle):.4f}s vs ideal {period(1.0):.4f}s")
    print("\n=== energy exchange (L=1m, m=0.5kg, 40 deg) ===")
    rows, total = energy_profile(1.0, 0.5, 40)
    print(f"  total energy {total} J (conserved, ignoring friction)")
    print(f"  {'angle':>7} {'PE J':>8} {'KE J':>8} {'speed m/s':>10}")
    for angle, pe, ke, speed in rows:
        print(f"  {angle:7} {pe:8} {ke:8} {speed:10}")
    print("\n=== timing experiment: 10 swings, seeded human error ===")
    rng = random.Random(12)
    for length in [0.5, 1.0]:
        trials = [measure_period(length, 10, rng) for _ in range(3)]
        print(f"  L={length}m true T={period(length):.3f}s trials (total, per-swing): {trials}")
    print("\nmass check: period formula has no mass term - heavy and light bobs swing together")

def extra_demo():
    print("\n=== Foucault-style rotation note ===")
    print("  a long pendulum's swing plane appears to rotate as Earth turns")
    print("  full apparent rotation at the poles takes about 24 hours")
    print(f"  at latitude 23.5N (near Sagwara) it takes ~{24/math.sin(math.radians(23.5)):.1f} hours")
    print("\n=== damping simulation (amplitude decay) ===")
    amplitude = 40.0
    for swing in range(0, 21, 5):
        print(f"  after {swing:2} swings amplitude ~{amplitude:.1f} deg, "
              f"T={corrected_period(1.0, amplitude):.4f}s")
        amplitude *= 0.82 ** 5
    print("  as amplitude decays, period settles to the small-angle value")
    print("\n=== grandfather clock check ===")
    print(f"  0.994 m pendulum: T={period(0.994):.4f}s, ticks {86400/period(0.994):.0f} times/day")

NOTES = [
    "Galileo noticed period is nearly independent of amplitude",
    "Huygens built the first pendulum clock in 1656",
    "Gravity varies slightly by altitude and latitude, shifting T",
    "Timing many swings and dividing reduces human reaction error",
]

def print_notes():
    print("\nnotes:")
    for note in NOTES:
        print(f"  - {note}")

if __name__ == "__main__":
    main()
    extra_demo()
    print_notes()
