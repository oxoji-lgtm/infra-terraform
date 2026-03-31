import os
from infra_terraform import TerraformRunner

def main():
    terraform_runner = TerraformRunner(
        terraform_dir='/path/to/terraform',
        workspace='dev',
        terraform_vars={
            'region': 'us-west-2',
            'instance_type': 't2.micro'
        },
        terraform_config='main.tf',
        terraform_destroy=False
    )

    terraform_runner.apply()

if __name__ == "__main__":
    main()