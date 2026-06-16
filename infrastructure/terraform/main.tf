resource "kubernetes_namespace" "quantmind" {

  metadata {

    name = var.namespace

    labels = {

      app         = "quantmind"

      environment = var.environment

    }

  }

}


resource "kubernetes_deployment" "quantmind" {

  metadata {

    name = "quantmind-api"

    namespace = kubernetes_namespace.quantmind.metadata[0].name

    labels = {

      app = "quantmind"

    }

  }

  spec {

    replicas = 3

    selector {

      match_labels = {

        app = "quantmind"

      }

    }

    template {

      metadata {

        labels = {

          app = "quantmind"

        }

      }

      spec {

        container {

          name  = "quantmind-api"

          image = var.image

          image_pull_policy = "IfNotPresent"

          port {

            container_port = 8000

          }

          resources {

            requests = {

              cpu    = "250m"

              memory = "512Mi"

            }

            limits = {

              cpu    = "1000m"

              memory = "1Gi"

            }

          }

        }

      }

    }

  }

}
