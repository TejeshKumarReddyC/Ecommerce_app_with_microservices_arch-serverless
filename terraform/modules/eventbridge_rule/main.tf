resource "aws_cloudwatch_event_rule" "this" {
  name        = var.rule_name
  description = "EventBridge rule for ${var.rule_name}"
  event_pattern = jsonencode({
    source = ["${var.rule_name}"]
  })
}

resource "aws_cloudwatch_event_target" "this" {
  rule      = aws_cloudwatch_event_rule.this.name
  arn       = var.lambda_arn
  target_id = "${var.rule_name}-target"
}

resource "aws_lambda_permission" "allow_eventbridge" {
  statement_id  = "AllowExecutionFromEventBridge-${var.rule_name}"
  action        = "lambda:InvokeFunction"
  function_name = var.lambda_arn
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.this.arn
}
