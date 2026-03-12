"""
Sprint Capacity & Story Points Calculator — CLI version
"""


def get_positive_float(prompt: str) -> float:
    """Prompt the user for a positive float value, re-asking on bad input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  ✖  Please enter a valid number.")
            continue
        if value <= 0:
            print("  ✖  Value must be greater than zero.")
            continue
        return value


def get_percentage(prompt: str) -> float:
    """
    Prompt the user for a percentage value between 0 and 100 (exclusive).
    Returns the value as a decimal fraction (e.g. 80 → 0.8).
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("  ✖  Please enter a valid number.")
            continue
        if not (0 < value < 100):
            print("  ✖  Value must be between 0 and 100 (exclusive).")
            continue
        return value / 100.0


def calculate_team_capacity(
    team_members: int,
    working_days: float,
    productive_hours_per_day: float,
    availability: float,
) -> float:
    """
    Calculate total team capacity in hours.

    Formula:
        team_capacity = team_members × working_days
                        × productive_hours_per_day × availability
    """
    return team_members * working_days * productive_hours_per_day * availability


def calculate_recommended_capacity(team_capacity: float, buffer: float) -> float:
    """
    Reduce total capacity by a buffer percentage to account for
    unplanned work, meetings, and interruptions.

    Formula:
        recommended_capacity = team_capacity × (1 - buffer)
    """
    return team_capacity * (1 - buffer)


def calculate_story_points(recommended_capacity: float, hours_per_point: float = 4.0) -> float:
    """
    Convert recommended capacity hours into story points.

    Assumption: 1 Story Point = 4 hours (configurable via hours_per_point).

    Formula:
        story_points = recommended_capacity / hours_per_point
    """
    return recommended_capacity / hours_per_point


def gather_inputs() -> dict:
    """Collect all sprint parameters from the user."""
    print("\n" + "=" * 50)
    print("  Sprint Capacity & Story Points Calculator")
    print("=" * 50 + "\n")
    print("Enter the sprint parameters below.\n")

    sprint_length   = get_positive_float("Sprint length (days)                   : ")
    working_days    = get_positive_float("Working days in the sprint              : ")
    team_members    = get_positive_float("Number of team members                  : ")
    prod_hours      = get_positive_float("Productive hours per person per day     : ")
    availability    = get_percentage(    "Team availability percentage (e.g. 80)  : ")
    buffer          = get_percentage(    "Buffer for unexpected work (e.g. 20)    : ")

    return {
        "sprint_length": sprint_length,
        "working_days": working_days,
        "team_members": team_members,
        "productive_hours_per_day": prod_hours,
        "availability": availability,
        "buffer": buffer,
    }


def print_summary(inputs: dict, team_capacity: float, recommended_capacity: float, story_points: float) -> None:
    """Print a formatted sprint capacity summary."""
    print("\n" + "=" * 50)
    print("         Sprint Capacity Summary")
    print("=" * 50)
    print(f"  Sprint length        : {inputs['sprint_length']:.0f} days")
    print(f"  Working days         : {inputs['working_days']:.0f} days")
    print(f"  Team members         : {inputs['team_members']:.0f}")
    print(f"  Productive hrs/day   : {inputs['productive_hours_per_day']:.1f} h")
    print(f"  Availability         : {inputs['availability'] * 100:.0f}%")
    print(f"  Buffer               : {inputs['buffer'] * 100:.0f}%")
    print("-" * 50)
    print(f"  Team Capacity (hours): {team_capacity:.1f} h")
    print(f"  Capacity after buffer: {recommended_capacity:.1f} h")
    print(f"  Estimated Story Points: {story_points:.0f} SP")
    print("=" * 50 + "\n")


def main() -> None:
    """Entry point — gather inputs, compute results, print summary."""
    inputs = gather_inputs()

    team_capacity = calculate_team_capacity(
        team_members=inputs["team_members"],
        working_days=inputs["working_days"],
        productive_hours_per_day=inputs["productive_hours_per_day"],
        availability=inputs["availability"],
    )

    recommended_capacity = calculate_recommended_capacity(team_capacity, inputs["buffer"])
    story_points = calculate_story_points(recommended_capacity)

    print_summary(inputs, team_capacity, recommended_capacity, story_points)


if __name__ == "__main__":
    main()
