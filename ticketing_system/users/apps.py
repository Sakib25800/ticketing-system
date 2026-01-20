from django.apps import AppConfig


class UsersConfig(AppConfig):
    name = "ticketing_system.users"
    verbose_name = "Users"

    def ready(self):
        """
        Override this method in subclasses to run code when Django starts.
        """
