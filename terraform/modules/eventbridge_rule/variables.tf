variable "rule_name" {
   description = "Name of the event bridge rule"
   type = string
}

variable "lambda_arn" {
   description = "ARN of the lambda function to be invoked"
   type = string
}

