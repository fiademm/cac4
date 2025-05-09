package access

default allow = false

allow {
  input.subject.role == "admin"
}

allow {
  input.subject.trust_score >= 75
  input.action == "read"
  input.resource.type == "document"
  input.context.risk_level == "low"
}