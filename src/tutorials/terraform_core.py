# src/tutorials/terraform_core.py

import re

TUTORIAL_CATEGORY = "Terraform: Core Workflow"

TUTORIALS = {
    "tf_1_1": {
        "name": "Basic Terraform Workflow (init, plan, apply)",
        "description": "Learn the basic Terraform workflow: init, plan, and apply.",
        "skills_learned": [
            "Initializing a Terraform configuration with `terraform init`",
            "Previewing changes with `terraform plan`",
            "Applying changes with `terraform apply`",
            "Understanding the full `init -> plan -> apply` workflow"
        ],
        "steps": [
            {
                "text": "Welcome to the Terraform tutorials!\n\nTerraform is an Infrastructure as Code (IaC) tool that lets you define and provision infrastructure using configuration files.\n\nBefore running any other commands, you must initialize the working directory. This downloads required providers and prepares the environment.\n\nType `terraform init` to begin.",
                "expected_command": "terraform init",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=0, clear_terraform_config=True),
                "reference_id": "tf_cmd_init"
            },
            {
                "text": "Great! Now that the directory is initialized, you should preview the changes Terraform will make. The `terraform plan` command creates an execution plan without changing your actual infrastructure.\n\nType `terraform plan` to see what will happen.",
                "expected_command": "terraform plan",
                "reference_id": "tf_cmd_plan"
            },
            {
                "text": "The plan shows that Terraform will create 1 new node. This looks correct.\n\nNow, let's apply this plan to create the infrastructure.\n\nType `terraform apply`.",
                "expected_command": "terraform apply",
                "reference_id": "tf_cmd_apply"
            },
            {
                "text": "Excellent! You've applied the configuration and provisioned a new node.\n\nType `status` to see the current state of your cluster and verify the node was created.",
                "expected_command": "status"
            },
            {
                "type": "mcq",
                "text": "What is the correct order for the basic Terraform workflow?",
                "answers": [
                    "a) apply -> plan -> init",
                    "b) init -> plan -> apply",
                    "c) plan -> init -> apply"
                ],
                "correct_answer": "b",
                "final_step": True,
                "final_message": "You've successfully provisioned your first resource using the standard Terraform workflow!",
                "reference_id": "tf_workflow_basic"
            }
        ]
    },
    "tf_1_2": {
        "name": "Planning Your Changes (terraform plan)",
        "description": "Learn how to preview changes with `terraform plan` before applying them.",
        "skills_learned": [
            "Understanding `terraform plan` to preview changes",
            "Reading plan output (create, update, destroy)",
            "The `plan -> apply` workflow"
        ],
        "steps": [
            {
                "text": "In the last tutorial, you used `terraform apply` to immediately create infrastructure. In a real-world scenario, you'll want to preview the changes before you apply them. This is where `terraform plan` comes in.\n\nYour configuration has been updated to specify 3 nodes. Type `terraform plan` to see what changes Terraform intends to make.",
                "expected_command": "terraform plan",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=1, custom_setup="global TERRAFORM_CONFIG\nTERRAFORM_CONFIG = re.sub(r'count = \\d+', 'count = 3', TERRAFORM_CONFIG)"),
                "reference_id": "tf_cmd_plan"
            },
            {
                "text": "Notice Terraform plans to create 2 new nodes. This is a 'dry run' that shows the execution plan without making any changes.\nNow, apply these changes. Type `terraform apply`.",
                "expected_command": "terraform apply",
                "reference_id": "tf_cmd_apply"
            },
            {
                "text": "Great! You've successfully planned and applied changes.\nType `status` to confirm you now have 3 nodes.",
                "expected_command": "status"
            },
            {
                "type": "mcq",
                "text": "What is the purpose of `terraform plan`?",
                "answers": [
                    "a) To create a new configuration file.",
                    "b) To preview the changes that will be made to the infrastructure.",
                    "c) To immediately apply changes to the infrastructure."
                ],
                "correct_answer": "b",
                "final_step": True,
                "final_message": "You've mastered planning and applying changes!\nThis concludes the planning tutorial."
            }
        ]
    },
    "tf_1_3": {
        "name": "Destroying Resources (terraform destroy)",
        "description": "Learn how to destroy resources using `terraform destroy`.",
        "skills_learned": [
            "Using `terraform destroy` to remove resources",
            "Understanding resource lifecycle",
            "Cost management implications of idle resources"
        ],
        "steps": [
            {
                "text": "Just as you can create infrastructure, you can also destroy it. This is an important part of the resource lifecycle and is crucial for managing costs.\n\nYou currently have 3 nodes, but no jobs. Let's remove one of the nodes to save costs. Type `terraform destroy node-0`.\n\n**Note:** In real Terraform, `terraform destroy` would remove all resources defined in the configuration. In this simulator, you can destroy a single node for learning purposes.",
                "expected_command": "terraform destroy node-0",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=3),
                "reference_id": "tf_cmd_destroy"
            },
            {
                "text": "You've successfully destroyed `node-0`. This command terminates resources managed by Terraform.\nType `status` to confirm you now have 2 nodes.",
                "expected_command": "status"
            },
            {
                "type": "mcq",
                "text": "When would you use `terraform destroy`?",
                "answers": [
                    "a) To update existing resources.",
                    "b) To remove resources that are no longer needed.",
                    "c) To create new resources."
                ],
                "correct_answer": "b",
                "final_step": True,
                "final_message": "You've learned to destroy resources!\nThis concludes the destroy tutorial."
            }
        ]
    },
    "tf_1_4": {
        "name": "Initializing a Working Directory (terraform init)",
        "description": "Understand the purpose of `terraform init`.",
        "skills_learned": [
            "Understanding `terraform init`",
            "Initializing a Terraform working directory"
        ],
        "steps": [
            {
                "text": "Before you can run any other Terraform commands, you need to initialize your working directory. This command performs several different initialization steps in order to prepare the current working directory for use with Terraform.\n\nType `terraform init`.",
                "expected_command": "terraform init",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=0, clear_terraform_config=True),
                "reference_id": "tf_cmd_init"
            },
            {
                "type": "mcq",
                "text": "What is the main purpose of `terraform init`?",
                "answers": [
                    "a) To apply the configuration.",
                    "b) To download necessary providers and modules.",
                    "c) To destroy the infrastructure."
                ],
                "correct_answer": "b",
                "final_step": True,
                "final_message": "Terraform has successfully initialized the directory. You're now ready to apply configurations.\nThis concludes the initialization tutorial."
            }
        ]
    },
    "tf_1_5": {
        "name": "Validating Your Configuration (terraform validate)",
        "description": "Learn how to validate Terraform configurations.",
        "skills_learned": [
            "Understanding `terraform validate`",
            "Checking configuration syntax and consistency"
        ],
        "steps": [
            {
                "text": "After making changes to your Terraform configuration, it's good practice to validate it to catch syntax errors or inconsistencies before planning or applying. The `terraform validate` command is a great way to do this.\n\nType `terraform validate`.",
                "expected_command": "terraform validate",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=0),
                "reference_id": "tf_cmd_validate"
            },
            {
                "type": "mcq",
                "text": "What does `terraform validate` check for?",
                "answers": [
                    "a) It checks for security vulnerabilities.",
                    "b) It checks for syntax errors and internal consistency.",
                    "c) It checks for cost optimizations."
                ],
                "correct_answer": "b",
                "final_step": True,
                "final_message": "Terraform has validated the configuration. If there were any errors, they would be displayed here. This helps ensure your configuration is syntactically correct and internally consistent.\nThis concludes the validation tutorial."
            }
        ]
    },
    "tf_1_6": {
        "name": "Formatting Your Configuration (terraform fmt)",
        "description": "Learn how to format Terraform configurations using `terraform fmt`.",
        "skills_learned": [
            "Using `terraform fmt`",
            "Maintaining consistent code style"
        ],
        "steps": [
            {
                "text": "Consistent formatting improves readability and maintainability of your Terraform configurations. Terraform has a built-in command to automatically format your files.\n\nLet's introduce a formatting error and then fix it. Type `terraform apply` to create a node, then we'll mess up the config.",
                "expected_command": "terraform apply",
                "trigger": lambda game: game.setup_tutorial_state(jobs=0, nodes=0, custom_setup="global TERRAFORM_CONFIG\nTERRAFORM_CONFIG = re.sub(r'count = \\d+', 'count = 1', TERRAFORM_CONFIG)")
            },
            {
                "text": "Now, let's intentionally mess up the formatting of your Terraform configuration. Type `edit-terraform-config` and remove some indentation or add extra spaces.",
                "expected_command": "edit-terraform-config"
            },
            {
                "text": "Your configuration is now poorly formatted. To automatically fix this, type `terraform fmt`.",
                "expected_command": "terraform fmt",
                "reference_id": "tf_cmd_fmt"
            },
            {
                "type": "mcq",
                "text": "What is the purpose of `terraform fmt`?",
                "answers": [
                    "a) To fix semantic errors in the configuration.",
                    "b) To apply the configuration.",
                    "c) To rewrite configuration files to a canonical format and style."
                ],
                "correct_answer": "c",
                "final_step": True,
                "final_message": "Terraform has automatically reformatted your configuration. You can type `edit-terraform-config` again to see the changes, or just proceed.\nThis concludes the formatting tutorial."
            }
        ]
    }
}
