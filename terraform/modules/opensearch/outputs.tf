output "domain_endpoint" {
  value = aws_opensearch_domain.this[0].endpoint
  condition = var.enabled
}
