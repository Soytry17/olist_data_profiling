from logger import setup_logging
from configs.table import TABLES
from orchestrator import Orchestrator


def main():
    setup_logging()
    orchestrator = Orchestrator(TABLES)
    orchestrator.run()          # profile all tables
    # orchestrator.run(target_table="olist_customers")  # or a single table


if __name__ == "__main__":
    main()
