package access.custom

default allow = false

# hr_write policy
allow {
    input.subject.role == "manager"
    input.subject.department == "hr"
    input.action == "write"
    is_time_between(input.context.environment_time, 8, 18)
    input.trust_score >= 90
  }

is_time_between(ts, start, end) {
    parts := split(ts, "T")[1]
    hour := to_number(split(parts, ":")[0])
    hour >= start
    hour < end
  }