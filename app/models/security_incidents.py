# models/security_incident.py
class SecurityIncident:
    """Represents a cybersecurity incident."""

    def __init__(
        self,
        incident_id: int,
        incident_type: str,
        severity: str,
        status: str,
        description: str,
        timestamp: str | None = None,
    ):
        self.__id = int(incident_id)
        self.__incident_type = incident_type
        self.__severity = severity
        self.__status = status
        self.__description = description
        self.__timestamp = timestamp

    def get_id(self) -> int:
        return self.__id

    def get_severity(self) -> str:
        return self.__severity

    def get_status(self) -> str:
        return self.__status

    def get_description(self) -> str:
        return self.__description

    def update_status(self, new_status: str) -> None:
        self.__status = new_status

    def get_severity_level(self) -> int:
        mapping = {"low": 1, "medium": 2, "high": 3, "critical": 4}
        return mapping.get(self.__severity.lower(), 0)

    def __str__(self) -> str:
        short = (self.__description[:60] + "...") if len(self.__description) > 60 else self.__description
        return f"Incident {self.__id} [{self.__severity.upper()}] {short}"
