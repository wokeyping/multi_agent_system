from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.decision_agent import DecisionAgent
from utils.logger import logger

class Scheduler:
    def __init__(self):
        self.data_agent = DataAgent()
        self.analysis_agent = AnalysisAgent()
        self.decision_agent = DecisionAgent()

    def run_once(self):
        logger.info("=== Start Run ===")
        data = self.data_agent.run()
        analysis = self.analysis_agent.run(data)
        decision = self.decision_agent.run(analysis)
        logger.info(f"Final Decision: {decision}")
        logger.info("=== End Run ===\n")

    def run(self):
        for i in range(3):
            self.run_once()
