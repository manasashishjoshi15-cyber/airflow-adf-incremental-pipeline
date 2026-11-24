from airflow.sdk import dag,task
import pendulum
from airflow.providers.microsoft.azure.operators.data_factory import AzureDataFactoryRunPipelineOperator

@dag(

    dag_id="fintech_parameter_dag",
    start_date=pendulum.datetime(2026,11,1,tz="Asia/Kolkata"),
    schedule="@daily",
    # end_date=pendulum.datetime(2026,11,20,tz="Asia/Kolkata"),
    catchup=False,
    is_paused_upon_creation=True
)

def fintech_paramater_dag():
    trigger_adf_pl=AzureDataFactoryRunPipelineOperator(
        azure_data_factory_conn_id="azure_data_factory",
        task_id="azure_datafactory_trigger",
        pipeline_name="main_pl",
        factory_name="fintech-proj-adf",
        resource_group_name="mde-airflow-proj-rg",
        deferrable=True,
        parameters={"startdate": "{{ data_interval_start.to_iso8601_string() }}",
            "enddate": "{{ data_interval_end.to_iso8601_string() }}",
        }

        )

    trigger_adf_pl

fintech_paramater_dag()
