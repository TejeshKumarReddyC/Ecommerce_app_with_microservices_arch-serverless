variable "domain_name" {
  description = "Name of the OpenSearch domain"
  type        = string
}

variable "enabled" {
  description = "Whether to create the OpenSearch domain"
  type        = bool
  default     = true
}

variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}
