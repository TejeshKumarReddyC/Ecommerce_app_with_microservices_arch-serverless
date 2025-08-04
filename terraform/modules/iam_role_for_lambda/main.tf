resource "aws_iam_role" "lambda_exec" {
  name = "${var.service_name}-lambda-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17",
    Statement: [
      {
        Action: "sts:AssumeRole",
        Principal: {
          Service: "lambda.amazonaws.com"
        },
        Effect: "Allow",
        Sid: ""
      }
    ]
  })
}

resource "aws_iam_role_policy" "lambda_permissions" {
  name = "${var.service_name}-policy"
  role = aws_iam_role.lambda_exec.id

  policy = jsonencode({
    Version = "2012-10-17",
    Statement: [
      {
        Effect: "Allow",
        Action: [
          "logs:CreateLogGroup",
          "logs:CreateLogStream",
          "logs:PutLogEvents"
        ],
        Resource: "*"
      },
      {
        Effect: "Allow",
        Action: [
          "dynamodb:*"
        ],
        Resource: "*"
      },
      {
        Effect: "Allow",
        Action: [
          "sqs:*"
        ],
        Resource: "*"
      },
      {
        Effect: "Allow",
        Action: [
          "events:*"
        ],
        Resource: "*"
      },
      {
        Effect: "Allow",
        Action: [
          "es:*"
        ],
        Resource: "*"
      }
    ]
  })
}
