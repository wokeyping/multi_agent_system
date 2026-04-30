from utils.logger import logger

class AnalysisAgent:
    def run(self, data):
        if data["conversion_rate"] < 0.03:
            problem = "Low conversion"
        elif data["traffic"] < 2000:
            problem = "Low traffic"
        else:
            problem = "Normal"

        result = {"problem": problem}
        logger.info(f"[AnalysisAgent] {result}")
        return result
