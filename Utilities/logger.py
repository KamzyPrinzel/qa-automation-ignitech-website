import logging, os
from datetime import datetime

class LogGen():
    @staticmethod
    def loggen():
        logs_dir = "logs"
        os.makedirs(logs_dir, exist_ok=True)
        file_name = os.path.join(logs_dir,
                                 f"test_log_{datetime.now().strftime('%Y-%m-%d_%H_%M_%S')}.log")
        logger = logging.getLogger("opencart_logger")
        logger.setLevel(logging.INFO)

        if not logger.handlers:
            file_handler = logging.FileHandler(file_name)
            formatter =logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
            return logger