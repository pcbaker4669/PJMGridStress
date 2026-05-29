"""
PJMGridStress

Starter project for measuring reliability stress in PJM during the energy transition.

This repository is part of a broader research direction:
GridReliabilityTransition.
"""


from pathlib import Path


PROJECT_NAME = "PJMGridStress"
PAPER_TITLE = "Measuring Reliability Stress in PJM During the Energy Transition"


def main():
    print(PROJECT_NAME)
    print(PAPER_TITLE)

    data_raw = Path("data/raw")
    data_processed = Path("data/processed")
    figures = Path("outputs/figures")
    tables = Path("outputs/tables")

    print("\nProject folders:")
    print(f"Raw data:       {data_raw.resolve()}")
    print(f"Processed data: {data_processed.resolve()}")
    print(f"Figures:        {figures.resolve()}")
    print(f"Tables:         {tables.resolve()}")

    print("\nInitial research question:")
    print("What measurable patterns indicate reliability stress in PJM during the energy transition?")

    print("\nPlanned first data sources:")
    print("1. PJM Data Miner")
    print("2. EIA hourly electricity data")
    print("3. EPA eGRID, later for emissions context")

    print("\nNext steps:")
    print("1. Select one PJM dataset to load first.")
    print("2. Build a small data loader.")
    print("3. Create the first exploratory graph.")
    print("4. Begin defining a simple grid stress index.")


if __name__ == "__main__":
    main()