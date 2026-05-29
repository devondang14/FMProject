import random
import time
from playerStats import PREMIER_LEAGUE_TEAMS

# Formations
FORMATIONS = {
    "4-3-3": {
        "roles": ["GK", "CB", "CB", "LB", "RB", "CM", "CM", "CM", "LW", "RW", "ST"],
        "style": "balanced",
        "attack_boost": 1.05,
        "defense_boost": 1.05,
        "description": "Tiki-taka style. Possession-based",
        "counters": ["4-4-2", "5-3-2"],
        "countered_by": ["4-2-3-1", "3-5-2"],
    },
    "4-4-2": {
        "roles": ["GK", "CB", "CB", "LB", "RB", "LM", "CM", "CM", "RM", "ST", "ST"],
        "style": "balanced",
        "attack_boost": 1.08,
        "defense_boost": 1.03,
        "description": "Brexit",
        "counters": ["3-5-2", "5-3-2"],
        "countered_by": ["4-3-3", "4-2-3-1"],
    },
    "4-2-3-1": {
        "roles": ["GK", "CB", "CB", "LB", "RB", "CDM", "CDM", "CAM", "LW", "RW", "ST"],
        "style": "defensive",
        "attack_boost": 1.02,
        "defense_boost": 1.10,
        "description": "Double pivot counter",
        "counters": ["4-3-3", "4-4-2"],
        "countered_by": ["3-4-3", "3-5-2"],
    },
    "3-4-3": {
        "roles": ["GK", "CB", "CB", "CB", "LM", "CM", "CM", "RM", "LW", "RW", "ST"],
        "style": "attacking",
        "attack_boost": 1.12,
        "defense_boost": 0.95,
        "description": "Conte",
        "counters": ["4-2-3-1", "5-3-2"],
        "countered_by": ["4-4-2", "3-5-2"],
    },
    "3-5-2": {
        "roles": ["GK", "CB", "CB", "CB", "LM", "CM", "CDM", "CM", "RM", "ST", "ST"],
        "style": "balanced",
        "attack_boost": 1.06,
        "defense_boost": 1.06,
        "description": "Diamond midfield",
        "counters": ["4-3-3", "4-2-3-1"],
        "countered_by": ["4-4-2", "3-4-3"],
    },
    "5-3-2": {
        "roles": ["GK", "CB", "CB", "CB", "LB", "RB", "CM", "CM", "CM", "ST", "ST"],
        "style": "defensive",
        "attack_boost": 0.95,
        "defense_boost": 1.15,
        "description": "Park the bus",
        "counters": ["3-4-3", "4-4-2"],
        "countered_by": ["4-3-3", "3-5-2"],
    },
}

COUNTER_BONUS = 1.15
COUNTERED_PENALTY = 0.85

# Home and Away advantges (2 to 15 percent)
HOME_ADVANTAGE_MAX = 1.15
HOME_ADVANTAGE_MIN = 1.02

# Stat weighted for each position (Adjusted for Goalkeepers)
POSITION_STAT_WEIGHTS = {
    "GK":  {"gk_reflexes": 0.30, "gk_positioning": 0.25, "gk_handling": 0.20, "gk_diving": 0.15, "gk_kicking": 0.10},
    "CB":  {"defending": 0.5, "physical": 0.3, "passing": 0.1, "pace": 0.1},
    "LB":  {"defending": 0.3, "pace": 0.3, "passing": 0.2, "dribbling": 0.2},
    "RB":  {"defending": 0.3, "pace": 0.3, "passing": 0.2, "dribbling": 0.2},
    "CDM": {"defending": 0.4, "physical": 0.2, "passing": 0.3, "dribbling": 0.1},
    "CM":  {"passing": 0.35, "dribbling": 0.25, "defending": 0.2, "shooting": 0.2},
    "CAM": {"dribbling": 0.3, "passing": 0.35, "shooting": 0.25, "pace": 0.1},
    "LM":  {"pace": 0.3, "dribbling": 0.3, "passing": 0.2, "shooting": 0.2},
    "RM":  {"pace": 0.3, "dribbling": 0.3, "passing": 0.2, "shooting": 0.2},
    "LW":  {"pace": 0.3, "dribbling": 0.35, "shooting": 0.25, "passing": 0.1},
    "RW":  {"pace": 0.3, "dribbling": 0.35, "shooting": 0.25, "passing": 0.1},
    "ST":  {"shooting": 0.45, "pace": 0.25, "dribbling": 0.2, "physical": 0.1},
    "CF":  {"shooting": 0.4, "dribbling": 0.25, "pace": 0.2, "passing": 0.15},
}

# Player Class
class Player:
    def __init__(self, data: dict):
        self.name = data["name"]
        self.position = data["position"]
        self.overall = data["overall"]
        self.pace = data["pace"]
        self.shooting = data["shooting"]
        self.passing = data["passing"]
        self.dribbling = data["dribbling"]
        self.defending = data["defending"]
        self.physical = data["physical"]
        # Goalkeeper specific attributes
        self.gk_diving = data.get("gk_diving", 70)
        self.gk_handling = data.get("gk_handling", 70)
        self.gk_kicking = data.get("gk_kicking", 65)
        self.gk_positioning = data.get("gk_positioning", 70)
        self.gk_reflexes = data.get("gk_reflexes", 70)
        self.goals = 0
        self.assists = 0

    def contribution_score(self, slot_position=None):
        """Adjust stats based on the player's position to the formation"""
        pos = slot_position or self.position
        weights = POSITION_STAT_WEIGHTS.get(pos, POSITION_STAT_WEIGHTS["CM"])
        score = 0
        for stat, weight in weights.items():
            score += getattr(self, stat, 70) * weight
        return score

    def __str__(self):
        if self.position == "GK":
            return (f"{self.name:<26} | {self.position:<4} | OVR:{self.overall:>2} | "
                    f"DIV:{self.gk_diving:>2} HND:{self.gk_handling:>2} KCK:{self.gk_kicking:>2} "
                    f"POS:{self.gk_positioning:>2} REF:{self.gk_reflexes:>2}")
        else:
            return (f"{self.name:<26} | {self.position:<4} | OVR:{self.overall:>2} | "
                    f"PAC:{self.pace:>2} SHO:{self.shooting:>2} PAS:{self.passing:>2} "
                    f"DRI:{self.dribbling:>2} DEF:{self.defending:>2} PHY:{self.physical:>2}")

# Teams stats
class Team:
    def __init__(self, name: str, players: list, default_formation: str):
        self.name = name
        self.squad = [Player(p) for p in players]
        self.formation = default_formation if default_formation in FORMATIONS else "4-3-3"
        self.wins = 0
        self.draws = 0
        self.losses = 0
        self.points = 0
        self.goals_for = 0
        self.goals_against = 0
        self.games_played = 0
        self.form_history = []

    def avg_overall(self):
        return round(sum(p.overall for p in self.squad) / len(self.squad), 1)

    def calculate_form_factor(self):
        """Returns 0-1 form rating based on last 5 matches"""
        if not self.form_history:
            return 0.5
        last_5 = self.form_history[-5:]
        points_from_last_5 = sum(last_5)
        max_possible = len(last_5) * 3
        if max_possible == 0:
            return 0.5
        return points_from_last_5 / max_possible

    def get_home_advantage(self):
        """Home advantage that scales from 2% up to 15% based on their form"""
        form_factor = self.calculate_form_factor()
        advantage = HOME_ADVANTAGE_MIN + \
            (form_factor * (HOME_ADVANTAGE_MAX - HOME_ADVANTAGE_MIN))
        return advantage

    def attack_strength(self, opponent_formation=None, is_home=False):
        """Total attack stats with bonuses"""
        form = FORMATIONS[self.formation]
        attackers = [p for p in self.squad if p.position in [
            "ST", "CF", "LW", "RW", "CAM", "LM", "RM"]]
        base = sum(p.contribution_score() for p in attackers)
        multiplier = form["attack_boost"]

        if opponent_formation:
            if opponent_formation in form["counters"]:
                multiplier *= COUNTER_BONUS
            elif opponent_formation in form["countered_by"]:
                multiplier *= COUNTERED_PENALTY

        if is_home:
            multiplier *= self.get_home_advantage()
        return base * multiplier

    def defense_strength(self, opponent_formation=None, is_home=False):
        """Total stats with bonuses"""
        form = FORMATIONS[self.formation]
        defenders = [p for p in self.squad if p.position in [
            "GK", "CB", "LB", "RB", "CDM"]]
        base = sum(p.contribution_score() for p in defenders)
        multiplier = form["defense_boost"]

        if opponent_formation:
            if opponent_formation in form["counters"]:
                multiplier *= COUNTER_BONUS
            elif opponent_formation in form["countered_by"]:
                multiplier *= COUNTERED_PENALTY

        if is_home:
            multiplier *= self.get_home_advantage()
        return base * multiplier

    def get_recommended_formation(self, opponent_formation):
        best_formation = self.formation
        best_score = 0
        for form_name, form_data in FORMATIONS.items():
            if form_name == self.formation:
                continue
            if opponent_formation in form_data["counters"]:
                score = COUNTER_BONUS
            elif opponent_formation in form_data["countered_by"]:
                score = COUNTERED_PENALTY
            else:
                score = 1.0
            if score > best_score:
                best_score = score
                best_formation = form_name
        return best_formation

    def goal_diff(self):
        return self.goals_for - self.goals_against

    def update_form(self, result_points):
        """(3=win, 1=draw, 0=loss)"""
        self.form_history.append(result_points)
        if len(self.form_history) > 10:
            self.form_history.pop(0)

# Match simulation
class Match:
    def __init__(self, home: Team, away: Team):
        self.home = home
        self.away = away

    def simulate(self):
        """Goals are based on their attack and defensive stats with that are based on percentages"""
        home_attack = self.home.attack_strength(
            self.away.formation, is_home=True) + random.uniform(-50, 50)
        away_defense = self.away.defense_strength(
            self.home.formation, is_home=False) + random.uniform(-50, 50)
        away_attack = self.away.attack_strength(
            self.home.formation, is_home=False) + random.uniform(-50, 50)
        home_defense = self.home.defense_strength(
            self.away.formation, is_home=True) + random.uniform(-50, 50)

        home_xg = max(0, (home_attack - away_defense) /
                      120 + random.uniform(0.3, 1.8))
        away_xg = max(0, (away_attack - home_defense) /
                      120 + random.uniform(0.3, 1.8))

        home_goals = max(0, round(home_xg + random.gauss(0, 0.8)))
        away_goals = max(0, round(away_xg + random.gauss(0, 0.8)))

        events = self._generate_events(home_goals, away_goals)
        return home_goals, away_goals, events

    def _generate_events(self, hg, ag):
        """Goal Events"""
        events = []
        total = hg + ag
        if total == 0:
            return events
        minutes = sorted(random.sample(range(1, 91), min(total, 90)))

        h_pool = [p for p in self.home.squad if p.position in [
            "ST", "CF", "LW", "RW", "CAM", "CM"]]
        a_pool = [p for p in self.away.squad if p.position in [
            "ST", "CF", "LW", "RW", "CAM", "CM"]]

        h_weights = [p.shooting for p in h_pool]
        a_weights = [p.shooting for p in a_pool]

        """Randomizes goal scorers"""
        home_scorers = random.choices(
            h_pool, weights=h_weights, k=hg) if hg and h_pool else []
        away_scorers = random.choices(
            a_pool, weights=a_weights, k=ag) if ag and a_pool else []

        for i, m in enumerate(minutes):
            if i < hg:
                scorer = home_scorers[i]
                scorer.goals += 1
                events.append((m, self.home.name, scorer.name))
            else:
                scorer = away_scorers[i - hg]
                scorer.goals += 1
                events.append((m, self.away.name, scorer.name))

        events.sort(key=lambda x: x[0])
        return events

# UI
def divider(char="-", width=70):
    print(char * width)


def header(text):
    divider("=")
    print(f"  {text}")
    divider("=")


def pause():
    input("\n  [ Press ENTER to continue ] ")

# Team selections
def pick_team():
    header("SELECT YOUR CLUB")
    teams = sorted(PREMIER_LEAGUE_TEAMS.keys())
    for i, name in enumerate(teams, 1):
        avg = round(sum(p["overall"]
                    for p in PREMIER_LEAGUE_TEAMS[name]["players"]) / 11, 1)
        form = PREMIER_LEAGUE_TEAMS[name]["formation"]
        print(f"  {i:>2}. {name:<26} | Formation: {form:<8} | Avg OVR: {avg}")
    divider()
    while True:
        choice = input("  Pick a number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(teams):
            return teams[int(choice) - 1]
        print("  Invalid choice, try again.")

# Formation
def pick_formation(team: Team, opponent_formation=None):
    header(f"FORMATION — {team.name}")
    if opponent_formation:
        print(f"  Opponent using: {opponent_formation}")
        recommended = team.get_recommended_formation(opponent_formation)
        if recommended != team.formation:
            print(f"  Recommended counter: {recommended}")
        divider()
    form_list = list(FORMATIONS.keys())
    for i, f in enumerate(form_list, 1):
        info = FORMATIONS[f]
        marker = " <- current" if f == team.formation else ""
        print(f"  {i}. {f:<8} | {info['description']}{marker}")
    divider()
    choice = input("  Pick formation (or 0 to cancel): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(form_list):
        team.formation = form_list[int(choice) - 1]
        print(f"\n  Formation set to {team.formation}.")
    pause()

# Squad
def show_squad(team: Team):
    header(f"SQUAD — {team.name}  |  Formation: {team.formation}")
    has_gk = any(p.position == "GK" for p in team.squad)
    if has_gk:
        print(f"  {'Name':<26} | {'Pos':<4} | {'OVR':>3} | "
              f"{'DIV':>3} {'HND':>3} {'KCK':>3} {'POS':>3} {'REF':>3}")
    else:
        print(f"  {'Name':<26} | {'Pos':<4} | {'OVR':>3} | "
              f"{'PAC':>3} {'SHO':>3} {'PAS':>3} {'DRI':>3} {'DEF':>3} {'PHY':>3}")
    divider()
    for p in sorted(team.squad, key=lambda x: x.overall, reverse=True):
        print(f"  {p}")
    divider()
    print(f"  Team average OVR: {team.avg_overall()}")
    print(f"  Attack strength (neutral): {round(team.attack_strength())}")
    print(f"  Defense strength (neutral): {round(team.defense_strength())}")
    form_factor = team.calculate_form_factor()
    home_adv = team.get_home_advantage()
    form_text = "Excellent" if form_factor > 0.7 else "Good" if form_factor > 0.5 else "Poor" if form_factor < 0.3 else "Average"
    print(
        f"  Current form: {form_text} (Home advantage: +{int((home_adv-1)*100)}%)")
    pause()

# League table
def show_standings(league_teams: list, half_text=""):
    if half_text:
        header(f"PREMIER LEAGUE STANDINGS - {half_text}")
    else:
        header("PREMIER LEAGUE STANDINGS")
    sorted_teams = sorted(league_teams, key=lambda t: (
        t.points, t.goal_diff()), reverse=True)
    print(f"  {'#':<3} {'Club':<26} {'P':>3} {'W':>3} {'D':>3} {'L':>3} "
          f"{'GF':>4} {'GA':>4} {'GD':>5} {'Pts':>4} {'Form':>8}")
    divider()
    for i, t in enumerate(sorted_teams, 1):
        gd = t.goal_diff()
        gd_str = f"+{gd}" if gd > 0 else str(gd)
        form_str = ""
        if t.form_history:
            last_5 = t.form_history[-5:]
            form_str = "".join(
                ["W" if x == 3 else "D" if x == 1 else "L" for x in last_5])
        print(f"  {i:<3} {t.name:<26} {t.games_played:>3} {t.wins:>3} "
              f"{t.draws:>3} {t.losses:>3} {t.goals_for:>4} "
              f"{t.goals_against:>4} {gd_str:>5} {t.points:>4} {form_str:>8}")
    divider()
    pause()

# Lead goal scorers
def show_top_scorers(all_teams: list):
    header("TOP SCORERS")
    all_players = []
    for t in all_teams:
        for p in t.squad:
            if p.goals > 0:
                all_players.append((p.goals, p.name, t.name, p.position))
    if not all_players:
        print("  No goals scored yet.")
    else:
        all_players.sort(reverse=True)
        print(f"  {'#':<3} {'Player':<26} {'Club':<26} {'Pos':<5} {'Goals':>5}")
        divider()
        for i, (g, name, club, pos) in enumerate(all_players[:15], 1):
            print(f"  {i:<3} {name:<26} {club:<26} {pos:<5} {g:>5}")
    divider()
    pause()

# CPU formation
def ai_pick_formation(ai_team: Team, opponent_formation: str):
    """Make sures that the AI also plays the game and adjust their formation"""
    if random.random() < 0.7:
        counter_formations = [f for f, data in FORMATIONS.items()
                              if opponent_formation in data["counters"]]
        if counter_formations:
            ai_team.formation = random.choice(counter_formations)
            return True
    return False

# Matchday for the player
def play_match(player_team: Team, opponent: Team, is_home: bool):
    header(f"MATCHDAY  |  {player_team.name} vs {opponent.name}")
    ai_pick_formation(opponent, player_team.formation)

    location = "HOME" if is_home else "AWAY"
    print(f"  Location: {location}")
    print(
        f"  {player_team.name}: {player_team.formation}  ({FORMATIONS[player_team.formation]['description']})")
    print(
        f"  {opponent.name}: {opponent.formation}  ({FORMATIONS[opponent.formation]['description']})")

    if is_home:
        home_adv = player_team.get_home_advantage()
        print(f"  Home advantage: +{int((home_adv-1)*100)}%")
    print()

    home_attack = player_team.attack_strength(
        opponent.formation, is_home=is_home)
    away_defense = opponent.defense_strength(
        player_team.formation, is_home=not is_home)
    away_attack = opponent.attack_strength(
        player_team.formation, is_home=not is_home)
    home_defense = player_team.defense_strength(
        opponent.formation, is_home=is_home)

    print(
        f"  Attack strength   : {round(home_attack):>5}  vs  {round(away_defense):>5}")
    print(
        f"  Defense strength  : {round(home_defense):>5}  vs  {round(away_attack):>5}")
    divider()
    input("  Press ENTER to kick off... ")
    print()

    match = Match(player_team, opponent)
    home_goals, away_goals, events = match.simulate()

    print("    Match in progress...\n")
    time.sleep(0.8)

    if not events:
        print("  No goals.")
    for minute, team_name, scorer in events:
        print(f"  {minute:>2}' — GOAL! {scorer} ({team_name})")
        time.sleep(0.4)

    print()
    divider()
    print(
        f"  FINAL SCORE:  {player_team.name} {home_goals} – {away_goals} {opponent.name}")
    divider()

    # Update fixtures
    player_team.games_played += 1
    opponent.games_played += 1
    player_team.goals_for += home_goals
    player_team.goals_against += away_goals
    opponent.goals_for += away_goals
    opponent.goals_against += home_goals

    if home_goals > away_goals:
        result = "WIN"
        player_team.wins += 1
        player_team.points += 3
        opponent.losses += 1
        player_team.update_form(3)
        opponent.update_form(0)
    elif home_goals == away_goals:
        result = "DRAW"
        player_team.draws += 1
        player_team.points += 1
        opponent.draws += 1
        opponent.points += 1
        player_team.update_form(1)
        opponent.update_form(1)
    else:
        result = "LOSS"
        player_team.losses += 1
        opponent.wins += 1
        opponent.points += 3
        player_team.update_form(0)
        opponent.update_form(3)

    print(f"\n  Result: {result}")
    pause()

# Simulation for AI matches
def simulate_ai_match(t1: Team, t2: Team, t1_is_home: bool = True):
    """Simulate matches between two AI teams with their own home/away advantage and track results"""
    if t1_is_home:
        home_attack = t1.attack_strength(
            t2.formation, is_home=True) + random.uniform(-50, 50)
        away_defense = t2.defense_strength(
            t1.formation, is_home=False) + random.uniform(-50, 50)
        away_attack = t2.attack_strength(
            t1.formation, is_home=False) + random.uniform(-50, 50)
        home_defense = t1.defense_strength(
            t2.formation, is_home=True) + random.uniform(-50, 50)
    else:
        home_attack = t1.attack_strength(
            t2.formation, is_home=False) + random.uniform(-50, 50)
        away_defense = t2.defense_strength(
            t1.formation, is_home=True) + random.uniform(-50, 50)
        away_attack = t2.attack_strength(
            t1.formation, is_home=True) + random.uniform(-50, 50)
        home_defense = t1.defense_strength(
            t2.formation, is_home=False) + random.uniform(-50, 50)

    home_xg = max(0, (home_attack - away_defense) /
                  120 + random.uniform(0.3, 1.8))
    away_xg = max(0, (away_attack - home_defense) /
                  120 + random.uniform(0.3, 1.8))

    hg = max(0, round(home_xg + random.gauss(0, 0.8)))
    ag = max(0, round(away_xg + random.gauss(0, 0.8)))
    if hg > 0:
        h_pool = [p for p in t1.squad if p.position in [
            "ST", "CF", "LW", "RW", "CAM", "CM"]]
        if h_pool:
            h_weights = [p.shooting for p in h_pool]
            scorers = random.choices(h_pool, weights=h_weights, k=hg)
            for scorer in scorers:
                scorer.goals += 1

    if ag > 0:
        a_pool = [p for p in t2.squad if p.position in [
            "ST", "CF", "LW", "RW", "CAM", "CM"]]
        if a_pool:
            a_weights = [p.shooting for p in a_pool]
            scorers = random.choices(a_pool, weights=a_weights, k=ag)
            for scorer in scorers:
                scorer.goals += 1

    # Update match fixtures
    t1.games_played += 1
    t2.games_played += 1
    t1.goals_for += hg
    t1.goals_against += ag
    t2.goals_for += ag
    t2.goals_against += hg

    if hg > ag:
        t1.wins += 1
        t1.points += 3
        t2.losses += 1
        t1.update_form(3)
        t2.update_form(0)
    elif ag > hg:
        t2.wins += 1
        t2.points += 3
        t1.losses += 1
        t1.update_form(0)
        t2.update_form(3)
    else:
        t1.draws += 1
        t1.points += 1
        t2.draws += 1
        t2.points += 1
        t1.update_form(1)
        t2.update_form(1)


# MAIN GAME
def main():
    header("  FOOTBALL MANAGER PREMIER LEAGUE")

    # Team selection
    chosen_name = pick_team()
    data = PREMIER_LEAGUE_TEAMS[chosen_name]
    player_team = Team(chosen_name, data["players"], data["formation"])

    # Create AI teams
    ai_teams = []
    for name, d in PREMIER_LEAGUE_TEAMS.items():
        if name != chosen_name:
            ai_teams.append(Team(name, d["players"], d["formation"]))

    all_teams = [player_team] + ai_teams

    # 38 Games total for each team
    all_opponents = ai_teams[:]

    # First half of the season
    first_half = []
    for opponent in all_opponents:
        is_home_first = random.choice([True, False])
        first_half.append((opponent, is_home_first))
    random.shuffle(first_half)

    # Second half of the season
    second_half = []
    for opponent, was_home in first_half:
        second_half.append((opponent, not was_home))

    # Completes the season
    fixtures = first_half + second_half

    print(f"\n  You are managing: {player_team.name}")
    print(f"  Default formation: {player_team.formation}")
    print(f"  Squad avg OVR: {player_team.avg_overall()}")
    print(f"\n  ========== PREMIER LEAGUE SEASON - 38 MATCHES ==========")
    print(f"  First Half: 19 matches (play each team once)")
    print(f"  Second Half: 19 matches (return fixtures)")
    print(f"  Home advantage: +2% to +15% boost based on your form")
    pause()

    matchday = 1
    half_season_marker = len(first_half)
    total_matches = len(fixtures)

    for opponent, is_home in fixtures:
        while True:
            # Display the first half of the season
            if matchday <= half_season_marker:
                half_text = "FIRST HALF"
                games_remaining = half_season_marker - matchday
            else:
                half_text = "SECOND HALF"
                games_remaining = total_matches - matchday

            header(f"MATCHDAY {matchday} of {total_matches} - {half_text}")
            print(f"  Games remaining this half: {games_remaining}")
            location = "HOME" if is_home else "AWAY"
            print(f"  Location: {location}")
            print(f"  Opponent: {opponent.name}")
            print(f"  Their formation: {opponent.formation}")
            print(f"  Your formation: {player_team.formation}\n")

            print("  1. Play match")
            print("  2. Change formation")
            print("  3. View my squad")
            print("  4. League standings")
            print("  5. Top scorers")
            print("  6. Quit season")

            divider()
            choice = input("  Choose: ").strip()

            if choice == "1":
                play_match(player_team, opponent, is_home)

                # Simulates the ai matches for the day
                other_teams = [team for team in all_teams if team !=
                               player_team and team != opponent]
                random.shuffle(other_teams)

                for i in range(0, len(other_teams) - 1, 2):
                    if i + 1 < len(other_teams):
                        # home and away games
                        home_team = other_teams[i]
                        away_team = other_teams[i + 1]
                        simulate_ai_match(
                            home_team, away_team, t1_is_home=True)

                matchday += 1
                break

            elif choice == "2":
                pick_formation(player_team, opponent.formation)

            elif choice == "3":
                show_squad(player_team)

            elif choice == "4":
                show_standings(all_teams)

            elif choice == "5":
                show_top_scorers(all_teams)

            elif choice == "6":
                print("\n  Quitting season early...")
                show_standings(all_teams)
                return

        # Shows mid-season standings
        if matchday == half_season_marker + 1:
            print("\n" + "=" * 70)
            print("  MID-SEASON BREAK")
            print("  First half complete! Here are the standings at the halfway point:")
            print("=" * 70)
            show_standings(all_teams, "HALFWAY POINT")
            print("\n  Press ENTER to start the second half of the season...")
            pause()

    # End of season
    header("END OF SEASON")
    show_standings(all_teams)
    show_top_scorers(all_teams)

    # Final position of the league
    sorted_final = sorted(all_teams, key=lambda t: (
        t.points, t.goal_diff()), reverse=True)
    pos = next(i for i, t in enumerate(sorted_final, 1) if t == player_team)

    print(f"\n  ========== SEASON SUMMARY ==========")
    print(f"  FINAL LEAGUE POSITION: {pos}")
    print(
        f"  Record: W{player_team.wins} D{player_team.draws} L{player_team.losses}")
    print(f"  Points: {player_team.points}")
    print(f"  Goals For: {player_team.goals_for}")
    print(f"  Goals Against: {player_team.goals_against}")
    print(f"  Goal Difference: {player_team.goal_diff()}")

    if pos == 1:
        print("\n  *** CHAMPIONS! You won the Premier League! ***\n")
    elif pos <= 4:
        print(f"\n  *** {pos} place — Champions League qualification! ***\n")
    elif pos <= 6:
        print(
            f"\n  *** {pos} place — Europa League football next season. ***\n")
    elif pos <= 17:
        print(f"\n  {pos} place. Safe from relegation.\n")
    else:
        print(f"\n  *** {pos} place — RELEGATED! ***\n")


if __name__ == "__main__":
    main()
