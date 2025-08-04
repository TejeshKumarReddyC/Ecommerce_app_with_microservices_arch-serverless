resource "aws_sqs_queue" "this" {
     name = var.name
     tags = {
       Environment = "production"
       Service = var.name
  }
}

