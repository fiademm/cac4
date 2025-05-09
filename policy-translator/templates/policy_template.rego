package access.custom

default allow = false

# {{name}} policy
allow {
    input.subject.role == "{{role}}"
    input.subject.department == "{{department}}"
    input.action == "{{action}}"
    is_time_between(input.context.environment_time, {{start_hour}}, {{end_hour}})
    input.trust_score >= {{min_trust}}
  }

is_time_between(ts, start, end) {
    parts := split(ts, "T")[1]
    hour := to_number(split(parts, ":")[0])
    hour >= start
    hour < end
  }