terraform {
   required_providers {
     aws = {
        source = "hashicorp/aws"
        version = "-> 5.0"
      }
    }
   required_version = ">= 1.5.0"
}

provider "aws" {
   region = var.aws_region
}

locals {
   services = {
      order = { port = 5001, dynamodb = true, sqs = true, eventbridge = true }
      inventory = { port = 5002, dynamodb = true, sqs = false, eventbridge = true }
      cart = { port = 5003, dynamodb = true, sqs = true, eventbridge = false }
      cancel = { port = 5004, dynamodb = true, sqs = true, eventbridge = true }
      return = { port = 5005, dynamodb = true, sqs = true, eventbridge = true }
      search = { port = 5006, dynamodb = true, sqs = false, eventbridge = false, opensearch = true }
     }
}

#Lambda functions

module "lambda_services" {
   for_each = local.services
   source = "./modules/lambda_service"
   service_name = each.key
   zip_file = "${path.module}/../microservices/${each.key}/${each.key}.zip"
   handler = "app.lambda_handler"
   runtime = "python 3.11"
   environment_vars = {
     SERVICE_NAME = each.key
  }
}

#Dynamodb Tables
module "dynamodb_tables" {
    for_each = { for k, v in local.services : k => v if v.dynamodb }
    source = "./modules/dynamodb_table"
    table_name = each.key
    hash_key = "id"
   }

#SQS Queues

module "sqs_queues" {
    for_each = { for k, v in local.services : k => v if v.sqs }
    source = "./modules/sqs_queues"
    name = "${each.key}-queue"
}

# EventBridge Rules

module "eventbridge_rules" {
    for_each = { for k, v in local.services : k => v if v.eventbridge }
    source = "./modules/eventbridge_rule"
    rule_name =  "${each.key}-event"
    lambda_arn = module.lambda_services[each.key].lambda_arn
}

# Opensearch Domain
module "opensearch" {
   count = local.services.search.opensearch ? 1 : 0
   source = "./modules/opensearch"
   domain_name = "search-domain"
   depends_on = [module.lamda_services["search"]]
}


