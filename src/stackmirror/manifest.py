"""
Environment Manifest Handler.

Handles parsing, validation, and management of environment manifests.
Supports both YAML and JSON formats.
"""
import yaml
import json
import os
from typing import Dict, Any, Union


class EnvironmentManifest:
    """Represents an environment manifest with infrastructure, configuration, and data sync settings."""
    
    def __init__(self, data: Dict[str, Any]):
        """Initialize the manifest with data."""
        self._data = data
        self._validate()
    
    @classmethod
    def load_from_file(cls, filepath: str) -> 'EnvironmentManifest':
        """Load a manifest from a YAML or JSON file."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Manifest file not found: {filepath}")
            
        with open(filepath, 'r') as f:
            if filepath.endswith('.yaml') or filepath.endswith('.yml'):
                data = yaml.safe_load(f)
            elif filepath.endswith('.json'):
                data = json.load(f)
            else:
                raise ValueError("Unsupported manifest format. Use YAML or JSON.")
                
        return cls(data)
    
    def _validate(self):
        """Validate the manifest structure."""
        required_fields = ['name', 'version', 'infrastructure']
        for field in required_fields:
            if field not in self._data:
                raise ValueError(f"Missing required field in manifest: {field}")
                
        # Validate infrastructure section
        infra = self._data.get('infrastructure', {})
        if 'provider' not in infra:
            raise ValueError("Missing infrastructure provider")
            
        # Validate configuration section if present
        config = self._data.get('configuration', {})
        if 'ansible_playbooks' in config:
            if not isinstance(config['ansible_playbooks'], list):
                raise ValueError("ansible_playbooks must be a list")
                
        # Validate data_sync section if present
        data_sync = self._data.get('data_sync', {})
        if data_sync.get('enabled', False):
            if 'method' not in data_sync:
                raise ValueError("Data sync method required when enabled")
    
    @property
    def name(self) -> str:
        """Get the environment name."""
        return self._data['name']
        
    @property
    def version(self) -> str:
        """Get the manifest version."""
        return self._data['version']
        
    @property
    def description(self) -> str:
        """Get the environment description."""
        return self._data.get('description', '')
        
    @property
    def infrastructure(self) -> Dict[str, Any]:
        """Get the infrastructure definition."""
        return self._data['infrastructure']
        
    @property
    def configuration(self) -> Dict[str, Any]:
        """Get the configuration settings."""
        return self._data.get('configuration', {})
        
    @property
    def data_sync(self) -> Dict[str, Any]:
        """Get the data sync settings."""
        return self._data.get('data_sync', {})
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert the manifest back to a dictionary."""
        return self._data.copy()
        
    def save_to_file(self, filepath: str):
        """Save the manifest to a file."""
        with open(filepath, 'w') as f:
            if filepath.endswith('.yaml') or filepath.endswith('.yml'):
                yaml.dump(self._data, f, default_flow_style=False)
            elif filepath.endswith('.json'):
                json.dump(self._data, f, indent=2)
            else:
                raise ValueError("Unsupported file format. Use YAML or JSON.")