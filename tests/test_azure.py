from ai_incident_ops.azure.data_factory import DataFactoryClient
from ai_incident_ops.azure.data_lake import DataLakeStorageClient


def test_azure_clients_exist():
    # basic smoke check, instantiate with dummy values
    df = DataFactoryClient("sub", "rg", "factory")
    dl = DataLakeStorageClient("account", "container")
    assert df.subscription_id == "sub"
    assert dl.account_name == "account"
