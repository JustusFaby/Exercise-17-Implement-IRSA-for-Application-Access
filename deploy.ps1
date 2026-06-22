$ErrorActionPreference = "Stop"

Set-Location -Path "c:\Users\justu\Desktop\exercise-17\terraform"

Write-Host "Initializing Terraform..."
terraform init

Write-Host "Applying Terraform. This will take ~15 minutes to create the EKS cluster..."
terraform apply -auto-approve

Write-Host "Getting the IAM Role ARN..."
$iam_role_arn = terraform output -raw iam_role_arn

Set-Location -Path "c:\Users\justu\Desktop\exercise-17\k8s"

Write-Host "Updating ServiceAccount with the new Role ARN..."
(Get-Content service-account.yaml) -replace 'arn:aws:iam::REPLACE_ME:role/ex17-cluster-dynamodb-sa-role', $iam_role_arn | Set-Content service-account.yaml

Write-Host "Updating Kubeconfig..."
aws eks update-kubeconfig --region us-east-1 --name ex17-cluster

Write-Host "Applying Kubernetes manifests..."
kubectl apply -f configmap.yaml
kubectl apply -f service-account.yaml
kubectl apply -f job.yaml

Write-Host "Deployment completed. Please check the job logs by running: kubectl logs job/dynamo-irsa-test"
