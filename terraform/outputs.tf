output "lambda_functions" {
  value = {
    for svc, mod in module.lambda_services :
    svc => mod.lambda_function_name
  }
}

output "dynamodb_tables" {
  value = {
    for svc, mod in module.dynamodb_tables :
    svc => mod.table_name
  }
}

output "sqs_queues" {
  value = {
    for svc, mod in module.sqs_queues :
    svc => mod.queue_name
  }
}

output "eventbridge_rules" {
  value = {
    for svc, mod in module.eventbridge_rules :
    svc => mod.rule_name
  }
}

output "opensearch_endpoint" {
  value       = module.opensearch[0].endpoint
  description = "OpenSearch endpoint (if search service enabled)"
  condition   = length(module.opensearch) > 0
}
