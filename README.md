# AI Ops Simulator Tutorials

A text-based command-line tool designed to provide interactive tutorials on various AI Operations (AI Ops) tools and concepts. This simulator focuses on practical, hands-on learning through a command-line interface.

## Concept

The AI Ops Simulator Tutorials guide you through key aspects of managing AI workloads and infrastructure using simulated environments. Each tutorial focuses on a specific tool or concept, allowing you to practice commands and understand their impact in a controlled setting.

## Features

- **Interactive CLI Tutorials**: Learn by doing with step-by-step instructions and immediate feedback.
- **Tool-Specific Modules**: Tutorials are organized by popular AI Ops tools and frameworks:
    -   **Kubernetes**: Core concepts for container orchestration.
    -   **Kubeflow**: MLOps workflows and pipeline management.
    -   **Terraform**: Infrastructure as Code for provisioning and managing resources.
    -   **JAX**: Accelerated computing for high-performance numerical operations.
    -   **PyTorch**: Deep learning model training and deployment.
    -   **ONNX**: Model optimization and interoperability.
- **Simulated Environments**: Practice commands in a safe, mock environment without affecting real systems.
- **Structured Documentation References**: Key commands and concepts are now linked to a central store of official documentation, including URLs and exact quotes, enabling future verification and updates.

## Tutorials

The simulator includes a comprehensive set of interactive tutorials designed to guide you through the core concepts and advanced features of various AI Ops tools.

To access the tutorials, type `tutorial list` for a list of available tutorials, `tutorial show <ID>` to see the skills offered by a specific tutorial, or `tutorial start <ID>` to begin a tutorial.

## Requirements

- Python 3.x
- `rich` library
- `pytest` library

## Installation & Setup

1.  **Clone the repository (or use the existing files):**
    ```bash
    git clone <repository_url>
    cd ai-ops-simulator
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Linux/macOS
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Use

To start the tutorial simulator, run the `main.py` script:

```bash
python src/main.py
```

Once started, you can use the `tutorial` command to explore and begin learning. During a tutorial, you can type `docs` to view relevant documentation for the current step.

## Automated Testing

To ensure the quality and correctness of tutorials, an automated testing framework has been implemented. These tests simulate a user progressing through a tutorial, verifying both the internal application state and the console output at each step.

To run the tests:

```bash
PYTHONPATH=. pytest tests/
```

## Help Commands

### General Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `help`                                    | Displays this help message.                                 |
| `tutorial [list|show|start <id>]`         | Lists tutorials, shows skills for one, or starts one. This is the main way to learn about different tools. |
| `docs`                                    | Displays documentation for the current tutorial step.       |
| `exit`                                    | Quits the application.                                      |

### Simulated Kubernetes Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `kubectl apply -f <file>`                 | Simulates applying a Kubernetes manifest to deploy resources. |

### Simulated Kubeflow Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `kfctl apply -V -f <file>`                | Simulates deploying Kubeflow components.                    |
| `kfp run submit <file>`                   | Simulates submitting a Kubeflow pipeline.                   |

### Simulated Terraform Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `terraform plan`                          | Previews changes from the simulated cluster configuration.  |
| `terraform apply [ -target=<node_id> ]`   | Provisions resources based on the configuration in the simulated cluster, optionally targeting a specific node. |
| `terraform destroy <node_id>`             | Destroys a specific node in the simulated cluster.          |
| `terraform show`                          | Displays the current simulated Terraform state.             |
| `terraform import <node_id>`              | Imports an unmanaged node into the simulated Terraform state. |
| `terraform init`                          | Initializes a simulated Terraform working directory.        |
| `terraform validate`                      | Checks simulated Terraform configuration files for syntax and consistency. |
| `terraform fmt`                           | Rewrites simulated Terraform configuration files to a canonical format. |
| `edit-terraform-config`                   | Allows direct editing of the mock Terraform configuration used in tutorials. |

### Simulated JAX Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `jax-jit`                   | Simulates JIT compiling a function for performance with JAX. |

### Simulated PyTorch Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `status`                                  | Shows the current state of the simulated cluster and resource utilization. |
| `ls-jobs`                                 | Lists all incoming jobs in the simulated queue.             |
| `submit <job_id> <node_id>`               | Submits a job to a specific node in the simulated cluster.  |
| `show-job <job_id>`                       | Provides detailed information about a simulated job.        |
| `debug <job_id>`                          | Shows an error log for a failed simulated job.              |

### Simulated ONNX Commands

| Command                                   | Description                                                 |
| :---------------------------------------- | :---------------------------------------------------------- |
| `convert-onnx <job_id>`                   | Converts a completed simulated model to ONNX format for optimization. |

## Summary of Recent Work

Over the past day, significant improvements have been made to the AI Ops Simulator Tutorials, focusing on enhancing tutorial quality, robustness, and maintainability:

*   **Comprehensive Tutorial Review & Fixes**:
    *   All existing Terraform tutorials (`terraform_core.py`, `terraform_advanced.py`, `terraform_real_world.py`), Kubeflow (`kubeflow.py`), Kubernetes (`kubernetes.py`), ONNX (`onnx.py`), JAX (`jax.py`), CUDA (`cuda.py`), and Prometheus (`prometheus.py`) tutorials were thoroughly reviewed.
    *   Numerous bugs were identified and fixed across command handlers (`kubeflow_commands.py`, `tutorial_commands.py`, `pytorch_commands.py`, `terraform_commands.py`) related to command dispatch, tutorial advancement, and method signatures.
    *   Regex and string formatting issues in `src/tutorial_manager.py` were resolved to ensure correct parsing of Terraform configurations.
    *   The `tf_1_1` tutorial was completely rewritten to provide a logical, step-by-step introduction to the basic Terraform workflow (`init`, `plan`, `apply`, `status`), addressing previous inconsistencies.

*   **Robust Automated Testing Framework**:
    *   A new automated testing framework was implemented using `pytest`. This framework goes beyond simple completability checks, performing detailed step-by-step verification of both the internal application state and the console output for each tutorial.
    *   `pytest` was added to `requirements.txt`.
    *   A rigorous test (`tests/test_tutorials.py`) was developed for the `tf_1_1` tutorial, serving as a high-quality template for future tutorial tests.

*   **Structured Documentation References**:
    *   A new system for managing documentation references was introduced to ensure tutorials remain up-to-date and verifiable.
    *   A central store for documentation links and quotes was created in `src/references.py`.
    *   All tutorial steps that introduce commands or concepts were refactored to link to this central store using a `reference_id`.
    *   A new `docs` command was added, allowing users to easily access relevant documentation quotes for the current tutorial step.
    *   The main application loop (`main.py`) was updated to integrate this new reference system and fix a previous bug with duplicated MCQ logic.

These changes significantly improve the reliability, clarity, and future-proof nature of the AI Ops Simulator Tutorials.
