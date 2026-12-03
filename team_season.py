class TeamSeason():
    def __init__(
            self,
            team_name,
            year,
            wins,
            losses,
            ot_losses,
            win_pct,
            goals_for,
            goals_agnst
    ):
        self.team_name = team_name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = ot_losses
        self.win_pct = win_pct
        self.goals_for = goals_for
        self.goals_agnst = goals_agnst

    def goal_diff (self):
        return self.goals_for - self. goals_agnst

    def winning_record (self):
        return self.win_pct > .500

    def to_dict (self):
        return{
            "Team": self.team_name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "OT_Losses": self.ot_losses,
            "Win_Pct": self.win_pct,
            "Goals_For": self.goals_for,
            "Goals_Against": self.goals_agnst,
            "Goal_Diff": self.goal_diff(),
            "Winning_Record?": self.winning_record()
        }
