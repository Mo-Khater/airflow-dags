from datetime import datetime, timezone

from airflow.sdk import dag, task


@dag(
    dag_id="eks_hello_world",
    schedule=None,
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    tags=["eks", "test"],
)
def eks_hello_world():


    @task
    def hello():
        print("Hello from Apache Airflow running on AWS EKS!")

    @task
    def show_environment():
        import platform

        print(f"Python version: {platform.python_version()}")
        print(f"Hostname: {platform.node()}")

    hello() >> show_environment()


eks_hello_world()