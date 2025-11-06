# StackMirror

A replication utility that clones an entire environment definition — VMs, containers, or even full Ansible roles — into a new environment (e.g., dev → staging → prod).

## Features

- Reads an environment manifest (YAML or JSON)
- Uses Terraform and Ansible hooks to rebuild the same environment elsewhere
- Includes optional data sync (rsync/S3/MinIO)
- Built-in integrity verification after deployment
- Shows: Environment portability, disaster recovery thinking, and repeatable IaC workflows

## Architecture

```
stackmirror/
├── src/
│   ├── __init__.py
│   ├── cli.py          # Command line interface
│   ├── manifest.py     # Manifest parsing and validation
│   ├── terraform.py    # Terraform integration
│   ├── ansible.py      # Ansible integration
│   ├── sync.py         # Data synchronization
│   └── verify.py       # Integrity verification
├── examples/
│   ├── simple.yaml
│   └── complex.json
├── tests/
├── docs/
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Clone an environment from dev to staging
stackmirror --source-manifest environments/dev.yaml --target-env staging

# Clone with data sync
stackmirror --source-manifest environments/dev.yaml --target-env staging --sync-data

# Verify environment integrity
stackmirror --verify --target-env staging
```

## Manifest Format

### YAML Example

```yaml
name: development-environment
version: 1.0
description: Development environment for our web application

infrastructure:
  provider: aws
  region: us-west-2
  resources:
    - type: ec2_instance
      name: web-server
      ami: ami-12345678
      instance_type: t3.medium
      count: 2
    
    - type: rds_instance
      name: database
      engine: postgres
      version: 13.2
      instance_class: db.t3.medium

configuration:
  ansible_playbooks:
    - path: playbooks/setup-web.yaml
      hosts: web-servers
    - path: playbooks/setup-db.yaml
      hosts: databases
  
  container_images:
    - name: web-app
      registry: docker.io
      repository: myorg/web-app
      tag: latest

data_sync:
  enabled: true
  method: s3
  bucket: my-backup-bucket
  paths:
    - /var/lib/mysql
    - /opt/application/data
```

### JSON Example

```json
{
  "name": "production-environment",
  "version": "1.0",
  "description": "Production environment for our web application",
  "infrastructure": {
    "provider": "aws",
    "region": "us-east-1",
    "resources": [
      {
        "type": "ec2_instance",
        "name": "web-server",
        "ami": "ami-12345678",
        "instance_type": "c5.xlarge",
        "count": 4
      },
      {
        "type": "rds_instance",
        "name": "database",
        "engine": "postgres",
        "version": "13.2",
        "instance_class": "db.r5.large"
      }
    ]
  },
  "configuration": {
    "ansible_playbooks": [
      {
        "path": "playbooks/setup-web.yaml",
        "hosts": "web-servers"
      },
      {
        "path": "playbooks/setup-db.yaml",
        "hosts": "databases"
      }
    ],
    "container_images": [
      {
        "name": "web-app",
        "registry": "docker.io",
        "repository": "myorg/web-app",
        "tag": "v1.2.3"
      }
    ]
  },
  "data_sync": {
    "enabled": true,
    "method": "minio",
    "endpoint": "https://minio.example.com",
    "bucket": "prod-backups",
    "paths": [
      "/var/lib/postgresql",
      "/opt/application/data"
    ]
  }
}
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT