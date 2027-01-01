"""
Second example app used to test cache-key isolation across apps with identical model names.
"""
from django.apps import AppConfig


class Example2Config(AppConfig):
    name = 'example2'
