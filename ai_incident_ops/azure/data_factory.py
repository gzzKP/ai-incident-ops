class DataFactoryClient:
    """Placeholder for Azure Data Factory integration.

    When the project is extended to run on Azure, this class will be
    responsible for creating and managing pipelines, handling triggers, and
    monitoring execution. For now it's a lightweight stub that documents the
    expected interface.
    """

    def __init__(self, subscription_id: str, resource_group: str, factory_name: str):
        self.subscription_id = subscription_id
        self.resource_group = resource_group
        self.factory_name = factory_name

    # TODO: implement methods such as create_pipeline, run_pipeline, etc.
