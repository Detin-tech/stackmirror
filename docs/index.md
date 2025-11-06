# StackMirror Documentation

## Overview

StackMirror is a powerful tool for replicating entire environment definitions across different infrastructures. It enables seamless cloning of development environments to staging or production, supporting disaster recovery scenarios and ensuring consistent infrastructure deployments.

## Key Concepts

### Environment Manifest

The environment manifest is the core of StackMirror. It defines everything about an environment including:

- Infrastructure resources (VMs, databases, load balancers, etc.)
- Configuration details (Ansible playbooks, container images)
- Data synchronization settings

### Deployment Pipeline

1. **Manifest Parsing**: StackMirror reads and validates the source environment manifest
2. **Infrastructure Provisioning**: Using Terraform to create required resources
3. **Configuration Management**: Applying configurations with Ansible playbooks
4. **Data Synchronization**: Transferring data using rsync, S3, or MinIO
5. **Verification**: Validating that the target environment matches specifications

## Installation

```bash
pip install stackmirror
```

Or clone the repository and install locally:

```bash
git clone https://github.com/yourusername/stackmirror.git
cd stackmirror
pip install -e .
```

## Usage Examples

### Basic Environment Cloning

```bash
stackmirror clone --source-manifest environments/dev.yaml --target-env staging
```

### Clone with Data Synchronization

```bash
stackmirror clone --source-manifest environments/dev.yaml --target-env staging --sync-data
```

### Verify Environment Integrity

```bash
stackmirror verify --target-env staging --manifest environments/staging.yaml
```

## Manifest Reference

### Infrastructure Section

Defines the cloud resources needed for the environment:

```yaml
infrastructure:
  provider: aws  # or gcp, azure
  region: us-west-2
  resources:
    - type: ec2_instance
      name: web-server
      ami: ami-12345678
      instance_type: t3.medium
```

### Configuration Section

Specifies how to configure the provisioned infrastructure:

```yaml
configuration:
  ansible_playbooks:
    - path: playbooks/setup-web.yaml
      hosts: web-servers
  
  container_images:
    - name: web-app
      registry: docker.io
      repository: myorg/web-app
      tag: latest
```

### Data Sync Section

Controls how data is synchronized between environments:

```yaml
data_sync:
  enabled: true
  method: s3  # or rsync, minio
  bucket: my-backup-bucket
  paths:
    - /var/lib/mysql
    - /opt/application/data
```

## Extending StackMirror

StackMirror is designed to be extensible. You can add support for:

- New cloud providers
- Additional configuration management tools
- Different data synchronization methods
- Custom verification checks

## API Reference

### EnvironmentManifest

The `EnvironmentManifest` class handles parsing and validation of environment manifests.

#### Methods

- `load_from_file(filepath)`: Load a manifest from a file
- `to_dict()`: Convert the manifest to a dictionary
- `save_to_file(filepath)`: Save the manifest to a file

#### Properties

- `name`: Environment name
- `version`: Manifest version
- `description`: Environment description
- `infrastructure`: Infrastructure definition
- `configuration`: Configuration settings
- `data_sync`: Data synchronization settings

## Troubleshooting

### Common Issues

1. **Terraform not found**: Ensure Terraform is installed and in PATH
2. **Ansible playbooks failing**: Verify playbook paths and inventory files
3. **Data sync permissions**: Check credentials for S3/MinIO access

### Getting Help

For issues not covered in this documentation, please:

1. Check the GitHub issues page
2. Submit a detailed bug report if none exists
3. Include logs and manifest files (remove sensitive information)