class DataLakeStorageClient:
    """Placeholder for Azure Data Lake Storage integration.

    Future versions will provide methods for uploading and downloading datasets,
    listing containers, and interfacing with the rest of the pipeline. This
    stub exists so that other components can import a symbol without failing
    even though the actual behaviour isn't implemented yet.
    """

    def __init__(self, account_name: str, container: str, credential: str = None):
        self.account_name = account_name
        self.container = container
        self.credential = credential

    # TODO: add methods like upload_file, download_file, list_objects
