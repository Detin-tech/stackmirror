"""
StackMirror - A replication utility for cloning entire environment definitions.

This package provides tools to replicate infrastructure, configuration,
and data across different environments.
"""
__version__ = "0.1.0"
__author__ = "Your Name"

# Import key components for easier access
from .manifest import EnvironmentManifest
from .cli import main

__all__ = ["EnvironmentManifest", "main"]