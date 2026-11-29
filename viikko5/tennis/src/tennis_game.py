class TennisGame:
    def __init__(self, player1_name: str, player2_name: str) -> None:
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name: str) -> None:
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self) -> str:
        WINNING_CRITERIA = 4

        score_dict = {
            0: "Love",
            1: "Fifteen",
            2: "Thirty",
            3: "Forty",
        }

        if self.player1_score == self.player2_score:
            return self._tie_score()
        elif self.player1_score >= WINNING_CRITERIA or self.player2_score >= WINNING_CRITERIA:
            return self._advantage_score()

        return f"{score_dict[self.player1_score]}-{score_dict[self.player2_score]}"

    def _tie_score(self) -> str:
        match self.player1_score:
            case 0:
                return "Love-All"
            case 1:
                return "Fifteen-All"
            case 2:
                return "Thirty-All"
            case _:
                return "Deuce"

    def _advantage_score(self) -> str:
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        elif score_difference == -1:
            return "Advantage player2"
        elif score_difference >= 2:
            return "Win for player1"
        return "Win for player2"
