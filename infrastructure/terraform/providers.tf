terraform {

  required_version = ">= 1.7.0"

  required_providers {

    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.55"
    }

    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.31"
    }

    helm = {
      source  = "hashicorp/helm"
      version = "~> 2.14"
    }

  }

}


provider "aws" {

  region = var.aws_region

}


provider "kubernetes" {

  host                   = var.kubernetes_host

  cluster_ca_certificate = base64decode(
    var.kubernetes_ca_certificate,
  )

  token = var.kubernetes_token

}


provider "helm" {

  kubernetes {

    host = var.kubernetes_host

    cluster_ca_certificate = base64decode(
      var.kubernetes_ca_certificate,
    )

    token = var.kubernetes_token

  }

}
