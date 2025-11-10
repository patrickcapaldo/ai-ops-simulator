# src/references.py
"""
A centralized store for documentation references used in tutorials.
This allows for systematic verification and updates.
"""
from datetime import datetime

REFERENCES = {
    # Terraform
    "tf_cmd_init": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/init",
        "quote": "The terraform init command is used to initialize a working directory containing Terraform configuration files.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_plan": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/plan",
        "quote": "The terraform plan command creates an execution plan, which lets you preview the changes that Terraform plans to make to your infrastructure.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_apply": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/apply",
        "quote": "The terraform apply command executes the actions proposed in a Terraform plan.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_workflow_basic": {
        "url": "https://developer.hashicorp.com/terraform/cli/run",
        "quote": "The core Terraform workflow is to write, plan, and apply changes to infrastructure.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_destroy": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/destroy",
        "quote": "The terraform destroy command is a convenient way to destroy all of the remote objects managed by a particular Terraform configuration.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_show": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/show",
        "quote": "The terraform show command is used to provide human-readable output from a state or plan file.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_validate": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/validate",
        "quote": "The terraform validate command validates the configuration files in a directory, referring only to the configuration and not accessing any remote services such as remote state, provider APIs, etc.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_fmt": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/fmt",
        "quote": "The terraform fmt command is used to rewrite Terraform configuration files to a canonical format and style.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_import": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/import",
        "quote": "The terraform import command is used to import existing infrastructure into your Terraform state.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_flag_target": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/plan#resource-targeting",
        "quote": "The -target option can be used to focus Terraform's planning and applying operations on only a subset of resources.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "tf_cmd_state_list": {
        "url": "https://developer.hashicorp.com/terraform/cli/commands/state/list",
        "quote": "The terraform state list command is used to list resources within a Terraform state.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # Kubernetes
    "k8s_cmd_apply": {
        "url": "https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#apply",
        "quote": "Apply a configuration to a resource by file name or stdin.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "k8s_cmd_get": {
        "url": "https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#get",
        "quote": "Display one or many resources.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "k8s_concept_pod": {
        "url": "https://kubernetes.io/docs/concepts/workloads/pods/",
        "quote": "Pods are the smallest deployable units of computing that you can create and manage in Kubernetes.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # Kubeflow
    "kf_concept_pipelines": {
        "url": "https://www.kubeflow.org/docs/components/pipelines/overview/pipelines-overview/",
        "quote": "Kubeflow Pipelines is a platform for building and deploying portable, scalable machine learning (ML) workflows based on Docker containers.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "kf_concept_deployment": {
        "url": "https://www.kubeflow.org/docs/started/getting-started/",
        "quote": "Kubeflow can be deployed on any Kubernetes cluster, whether it is running on-prem or in the cloud.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "kf_sdk": {
        "url": "https://www.kubeflow.org/docs/components/pipelines/sdk/sdk-overview/",
        "quote": "The Kubeflow Pipelines SDK allows you to build, deploy, and manage your pipelines and components programmatically.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # ONNX
    "onnx_concept_overview": {
        "url": "https://onnx.ai/",
        "quote": "ONNX is an open format built to represent machine learning models. ONNX defines a common set of operators - the building blocks of ML and DL models - and a common file format to enable AI developers to use models with a variety of frameworks, tools, runtimes, and compilers.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "onnx_concept_pytorch": {
        "url": "https://pytorch.org/docs/stable/onnx.html",
        "quote": "PyTorch has native ONNX export via the torch.onnx.export() function. This produces an ONNX file that represents the model's computation graph.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # JAX
    "jax_concept_jit": {
        "url": "https://jax.readthedocs.io/en/latest/notebooks/just_in_time_compilation.html",
        "quote": "JAX’s jit transformation can be used to just-in-time compile and execute your functions on accelerators like GPUs and TPUs.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # CUDA
    "cuda_cmd_nvcc": {
        "url": "https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/index.html",
        "quote": "NVCC is a compiler driver that simplifies the process of compiling CUDA code. It can be used to compile CUDA source files into object files, and to link them with other object files to create executables and libraries.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "cuda_concept_host_device": {
        "url": "https://docs.nvidia.com/cuda/cuda-c-programming-guide/index.html#host-and-device",
        "quote": "The CUDA programming model assumes a system composed of a host and a device, each with its own separate memory. The host is the CPU and the device is the GPU.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },

    # Prometheus
    "prometheus_config_scrape_interval": {
        "url": "https://prometheus.io/docs/prometheus/latest/configuration/configuration/",
        "quote": "`scrape_interval`: How frequently to scrape targets by default.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
    "prometheus_concept_exporters": {
        "url": "https://prometheus.io/docs/instrumenting/exporters/",
        "quote": "Exporters are helper services that expose metrics from third-party systems as Prometheus metrics.",
        "last_verified": datetime(2025, 11, 10).isoformat(),
    },
}
