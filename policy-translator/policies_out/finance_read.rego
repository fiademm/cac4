package access.custom

default allow = false

# finance_read policy
allow {
    input.subject.role == "analyst"
    input.subject.department == "finance"
    input.action == "read"
    is_time_between(input.context.environment_time, 9, 17)
    input.trust_score >= 80
  }

is_time_between(ts, start, end) {
    parts := split(ts, "T")[1]
    hour := to_number(split(parts, ":")[0])
    hour >= start
    hour < end
  }