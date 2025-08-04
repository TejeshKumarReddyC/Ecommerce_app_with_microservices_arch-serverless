resource "aws_iam_role" "lambda_exec_role" {
  name = "${var.service_name}-lambda-exec-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
        Action = "sts:AssumeRole"
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "lambda_basic" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_lambda_function" "this" {
  function_name = "${var.service_name}-lambda"
  filename      = "${path.module}/../../../microservices/${var.service_name}/${var.service_name}.zip"
  source_code_hash = filebase64sha256("${path.module}/../../../microservices/${var.service_name}/${var.service_name}.zip")
  handler       = var.handler
  runtime       = var.runtime
  role          = aws_iam_role.lambda_exec_role.arn
  timeout       = 10

  environment {
    variables = var.environment_vars
  }
}

