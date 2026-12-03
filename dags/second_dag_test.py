
from datetime import datetime, timezone

from airflow.sdk import dag, task


@dag(
    dag_id="second_dag_test",
    description="Test multi-task execution and XCom on AWS EKS",
    start_date=datetime(2026, 12, 2, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["test", "eks", "kubernetes"],
)
def second_dag_test():

    @task
    def extract():
        print("Extracting data...")
        numbers = [10, 20, 30, 40, 50]
        print(f"Extracted: {numbers}")
        return numbers

    @task
    def transform(numbers):
        print("Transforming data...")
        result = sum(numbers)
        print(f"Sum: {result}")
        return result

    @task
    def load(result):
        print("Loading data...")
        print(f"Final result: {result}")
        print("Pipeline completed successfully!")

    numbers = extract()
    result = transform(numbers)
    load(result)


second_dag_test()
