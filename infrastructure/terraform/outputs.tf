output "namespace" {

  value = kubernetes_namespace.quantmind.metadata[0].name

}


output "deployment_name" {

  value = kubernetes_deployment.quantmind.metadata[0].name

}
