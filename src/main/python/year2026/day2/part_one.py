ROBOT_WAYPOINTS: str = "roygbv" * 1000


def part_one(inp: str) -> int:
    robot_waypoints: str = ROBOT_WAYPOINTS[1:]
    steps: int = 0
    for char in inp:
        while char != robot_waypoints[0]:
            robot_waypoints = robot_waypoints[1:]
            steps += 1
        robot_waypoints = robot_waypoints[1:]
        steps += 1

    return steps
