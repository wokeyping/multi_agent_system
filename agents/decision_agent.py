from utils.logger import logger

class DecisionAgent:
    def run(self, analysis):
        if analysis["problem"] == "Low conversion":
            decision = "Optimize product page + coupons"
        elif analysis["problem"] == "Low traffic":
            decision = "Increase ads + SEO"
        else:
            decision = "Keep strategy"

        logger.info(f"[DecisionAgent] {decision}")
        return decision
