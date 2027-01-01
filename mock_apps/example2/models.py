"""
Models for example2 app — same class names as example app to test cache-key isolation.
"""
from django.db import models

from config_models.models import ConfigurationModel


class ExampleConfig(ConfigurationModel):
    """
    Duplicate class name in a different app. Used to verify that cache keys do not
    collide with example.ExampleConfig even though the class name is identical.
    """
    cache_timeout = 300
    string_field = models.TextField()

    class Meta:
        app_label = 'example2'

    # ConfigurationModel.changed_by uses the class name for the reverse accessor,
    # so we must override it here to avoid clashing with example.ExampleConfig.
    changed_by = models.ForeignKey(
        'auth.User',
        null=True,
        on_delete=models.SET_NULL,
        related_name='example2_exampleconfig_set',
    )
