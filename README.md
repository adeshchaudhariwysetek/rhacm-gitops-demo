# RHACM GitOps Demo – Calculator Application

A hands-on project demonstrating application deployment across Kubernetes and OpenShift using Red Hat Advanced Cluster Management (RHACM), OpenShift GitOps and Argo CD.

## Project Objective

Build and deploy a Calculator web application across multiple clusters using a GitOps workflow.

The Git repository acts as the source of truth for application code and Kubernetes manifests.

## Architecture

```text
                 GitHub Repository
                        |
                        v
              OpenShift GitOps
                  (Argo CD)
                        |
                        v
              RHACM ApplicationSet
                        |
                 RHACM Placement
                        |
              Selected Managed Clusters
                  /           \
                 v             v
          Kubernetes        OpenShift
             Khalif          Cluster
                 |             |
                 v             v
          Calculator App  Calculator App
```

## Technology Stack

- Python and Flask – Calculator application
- Podman – Container image build
- Kubernetes – Container orchestration
- OpenShift – Enterprise Kubernetes platform
- RHACM – Multicluster management and placement
- OpenShift GitOps – GitOps operator
- Argo CD – Application synchronization
- GitHub – Source code and manifest repository

## Application Features

- Addition
- Subtraction
- Multiplication
- Division
- Health check endpoint

## Planned Repository Structure

```text
rhacm-gitops-demo/
├── README.md
├── app/
│   └── calculator/
│       ├── app.py
│       ├── requirements.txt
│       └── Dockerfile
├── manifests/
│   ├── base/
│   └── overlays/
│       ├── kubernetes/
│       └── openshift/
└── gitops/
    ├── placement.yaml
    └── applicationset.yaml
```

## Deployment Workflow

1. Develop the Calculator application.
2. Build and push the container image to a registry accessible by the target clusters.
3. Store Kubernetes and OpenShift manifests in this repository.
4. Configure Argo CD to monitor the Git repository.
5. Use RHACM Placement to select managed clusters.
6. Use ApplicationSet to generate Argo CD Applications.
7. Synchronize and deploy the application across selected clusters.
8. Verify application status and health.

## Learning Goals

- Understand RHACM multicluster application deployment.
- Understand Placement and PlacementDecision.
- Understand ApplicationSet with the RHACM cluster decision resource generator.
- Learn GitOps reconciliation and Argo CD synchronization.
- Deploy workloads to upstream Kubernetes and OpenShift.

## Project Status

In Progress – Repository and application setup.
