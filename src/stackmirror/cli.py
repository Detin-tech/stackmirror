"""
Command Line Interface for StackMirror.
"""
import click
import os
import sys
import yaml
import json
from .manifest import EnvironmentManifest
from .terraform import TerraformManager
from .ansible import AnsibleManager
from .sync import DataSyncManager
from .verify import VerificationManager

@click.group()
def main():
    """StackMirror - Clone entire environment definitions across infrastructures."""
    pass

@main.command()
@click.option('--source-manifest', '-s', required=True, 
              help='Path to the source environment manifest')
@click.option('--target-env', '-t', required=True,
              help='Target environment name')
@click.option('--sync-data', is_flag=True, default=False,
              help='Enable data synchronization')
def clone(source_manifest, target_env, sync_data):
    """Clone an environment from a manifest to a target environment."""
    try:
        # Load the manifest
        manifest = EnvironmentManifest.load_from_file(source_manifest)
        
        # Initialize managers
        terraform_mgr = TerraformManager(manifest)
        ansible_mgr = AnsibleManager(manifest)
        
        # Deploy infrastructure
        click.echo(f"Deploying infrastructure for {target_env}...")
        terraform_mgr.deploy(target_env)
        
        # Configure infrastructure
        click.echo(f"Configuring {target_env} environment...")
        ansible_mgr.configure(target_env)
        
        # Sync data if requested
        if sync_data and manifest.data_sync.get('enabled', False):
            click.echo("Synchronizing data...")
            sync_mgr = DataSyncManager(manifest)
            sync_mgr.sync(target_env)
        
        click.echo(f"Successfully cloned {source_manifest} to {target_env} environment")
        
    except Exception as e:
        click.echo(f"Error: {str(e)}", err=True)
        sys.exit(1)

@main.command()
@click.option('--target-env', '-t', required=True,
              help='Target environment to verify')
@click.option('--manifest', '-m', required=True,
              help='Path to the environment manifest')
def verify(target_env, manifest):
    """Verify the integrity of a deployed environment."""
    try:
        # Load the manifest
        env_manifest = EnvironmentManifest.load_from_file(manifest)
        
        # Run verification
        click.echo(f"Verifying {target_env} environment...")
        verifier = VerificationManager(env_manifest)
        results = verifier.verify(target_env)
        
        if results['success']:
            click.echo(f"Verification successful for {target_env} environment")
        else:
            click.echo(f"Verification failed for {target_env} environment", err=True)
            for failure in results['failures']:
                click.echo(f"  - {failure}", err=True)
            sys.exit(1)
            
    except Exception as e:
        click.echo(f"Error: {str(e)}", err=True)
        sys.exit(1)

if __name__ == '__main__':
    main()