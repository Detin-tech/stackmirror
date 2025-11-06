"""
Tests for the Environment Manifest module.
"""
import pytest
import os
import tempfile
from src.stackmirror.manifest import EnvironmentManifest


class TestEnvironmentManifest:
    """Test cases for EnvironmentManifest class."""
    
    def test_load_valid_yaml_manifest(self):
        """Test loading a valid YAML manifest."""
        yaml_content = """
name: test-environment
version: 1.0
description: Test environment
infrastructure:
  provider: aws
  region: us-west-2
  resources:
    - type: ec2_instance
      name: web-server
      ami: ami-12345678
      instance_type: t3.medium
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            f.write(yaml_content)
            temp_path = f.name
        
        try:
            manifest = EnvironmentManifest.load_from_file(temp_path)
            assert manifest.name == "test-environment"
            assert manifest.version == "1.0"
            assert manifest.description == "Test environment"
            assert manifest.infrastructure["provider"] == "aws"
        finally:
            os.unlink(temp_path)
    
    def test_load_valid_json_manifest(self):
        """Test loading a valid JSON manifest."""
        json_content = '''
{
  "name": "test-environment",
  "version": "1.0",
  "description": "Test environment",
  "infrastructure": {
    "provider": "aws",
    "region": "us-west-2",
    "resources": [
      {
        "type": "ec2_instance",
        "name": "web-server",
        "ami": "ami-12345678",
        "instance_type": "t3.medium"
      }
    ]
  }
}
'''
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write(json_content)
            temp_path = f.name
        
        try:
            manifest = EnvironmentManifest.load_from_file(temp_path)
            assert manifest.name == "test-environment"
            assert manifest.version == "1.0"
            assert manifest.description == "Test environment"
            assert manifest.infrastructure["provider"] == "aws"
        finally:
            os.unlink(temp_path)
    
    def test_invalid_manifest_missing_required_fields(self):
        """Test that invalid manifests raise appropriate errors."""
        yaml_content = """
version: 1.0
description: Test environment
# Missing required 'name' field
infrastructure:
  provider: aws
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            f.write(yaml_content)
            temp_path = f.name
        
        try:
            with pytest.raises(ValueError, match="Missing required field in manifest: name"):
                EnvironmentManifest.load_from_file(temp_path)
        finally:
            os.unlink(temp_path)
    
    def test_manifest_properties(self):
        """Test manifest property accessors."""
        data = {
            "name": "test-env",
            "version": "1.0",
            "description": "Test environment",
            "infrastructure": {
                "provider": "aws"
            },
            "configuration": {
                "ansible_playbooks": []
            },
            "data_sync": {
                "enabled": True
            }
        }
        
        manifest = EnvironmentManifest(data)
        
        assert manifest.name == "test-env"
        assert manifest.version == "1.0"
        assert manifest.description == "Test environment"
        assert manifest.infrastructure["provider"] == "aws"
        assert manifest.configuration["ansible_playbooks"] == []
        assert manifest.data_sync["enabled"] is True