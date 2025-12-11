# models/dataset.py
class Dataset:
    """Represents a data science dataset."""

    def __init__(self, dataset_id: int, name: str, rows: int, columns: int, uploaded_by: str, upload_date: str | None = None):
        self.__id = int(dataset_id)
        self.__name = name
        self.__rows = int(rows)
        self.__columns = int(columns)
        self.__uploaded_by = uploaded_by
        self.__upload_date = upload_date

    def get_id(self) -> int:
        return self.__id

    def get_name(self) -> str:
        return self.__name

    def get_shape(self) -> tuple:
        return (self.__rows, self.__columns)

    def get_uploader(self) -> str:
        return self.__uploaded_by

    def __str__(self) -> str:
        return f"Dataset {self.__id}: {self.__name} ({self.__rows} rows, {self.__columns} cols) by {self.__uploaded_by}"
