
class GameDecision:
    def decide(self, game_state):
        if not isinstance(game_state, dict):
            return {"action": "wait"}

        if game_state.get("enemy_detected"):
            return {"action": "combat"}

        if game_state.get("health", 100) < 30:
            return {"action": "find_healing"}

        if game_state.get("ammo", 0) == 0:
            return {"action": "find_ammo"}

        if game_state.get("loot_detected"):
            return {"action": "collect_loot"}

        return {"action": "explore"}
