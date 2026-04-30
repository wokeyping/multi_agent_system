import random
from utils.logger import logger

class DataAgent:
    def run(self):
        data = {
            "traffic": random.randint(1000, 5000),
            "conversion_rate": round(random.uniform(0.01, 0.1), 4),
            "sales": random.randint(50, 300)
        }
        logger.info(f"[DataAgent] {data}")
        return data
