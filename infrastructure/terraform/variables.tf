variable "aws_region" {

  type = string

  default = "ap-south-1"

}


variable "environment" {

  type = string

  default = "production"

}


variable "kubernetes_host" {

  type = string

  sensitive = true

}


variable "kubernetes_token" {

  type = string

  sensitive = true

}


variable "kubernetes_ca_certificate" {

  type = string

  sensitive = true

}


variable "namespace" {

  type = string

  default = "quantmind"

}


variable "image" {

  type = string

  description = "QuantMind container image"

}
