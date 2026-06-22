# Exercise 17: Implement IRSA for Application Access

## Objective
The objective of this project is to implement IAM Roles for Service Accounts (IRSA) on an Amazon EKS cluster. This allows an application running inside a Kubernetes Pod to access AWS DynamoDB securely without using any hardcoded AWS Access Keys.

## Architecture & Implementation
1. **AWS Infrastructure (Terraform)**:
   - Configures an Amazon EKS Cluster.
   - Automatically provisions an OIDC identity provider for the cluster.
   - Creates a DynamoDB table named `Exercise17Table`.
   - Creates an IAM Policy with least privilege access (`GetItem`, `PutItem`, `UpdateItem`) to the DynamoDB table.
   - Creates an IAM Role that assumes the Web Identity Trust Policy via the EKS OIDC provider.
2. **Kubernetes Resources (Manifests)**:
   - A `ServiceAccount` annotated with the IAM Role ARN.
   - A Kubernetes `Job` that runs a Python script (via Boto3) to interact with DynamoDB.
   - The Boto3 SDK automatically assumes the IAM role mapped by IRSA without explicit AWS credentials.

## Demonstration
Check out the video demonstration showing the end-to-end execution of this project:
🎥 **[Watch the Demo Here](https://drive.google.com/file/d/14Gn-OBHRwEoMLYBEFHCM6V4nE-SYH2fi/view?usp=sharing)**

### How to Run
1. Apply the Terraform infrastructure:
   ```bash
   cd terraform
   terraform init
   terraform apply -auto-approve
   ```
2. Update the IAM Role ARN in `k8s/service-account.yaml`.
3. Deploy the Kubernetes manifests:
   ```bash
   kubectl apply -f k8s/configmap.yaml
   kubectl apply -f k8s/service-account.yaml
   kubectl apply -f k8s/job.yaml
   ```
4. View the successful execution:
   ```bash
   kubectl logs job/dynamo-irsa-test
   ```
