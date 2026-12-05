def get_semifinal_matchups(teams):
    teams_points = {}
    for team in teams:
        equip = team[0:3]
        path = team[5:]
        path = path.split("-")
        team_pontuation = 0
        i = 0
        for match in path:
            match i:
                case 0:
                    team_pontuation += int(match) * 3
                case 1:
                    team_pontuation += int(match) * 2
                case 2:
                    team_pontuation += int(match)
            i += 1
        teams_points[equip] = team_pontuation
    teams_points = dict(sorted(teams_points.items(), reverse=True, key=lambda item: item[1]))
    first = str(list(teams_points)[0])
    second = str(list(teams_points)[1])
    third = str(list(teams_points)[2])
    fourth = str(list(teams_points)[3])
    return f"The semi-final games will be {first} vs {fourth} and {second} vs {third}."

print(get_semifinal_matchups(["CAN: 2-2-0-1", "FIN: 2-2-1-0", "GER: 1-0-1-3", "SUI: 0-1-3-1", "SWE: 1-1-2-1", "USA: 2-1-0-2"]))