package access.financial

default allow = false

# Admins always allowed
allow if {
    input.subject.role == "admin"
}

# Financial analysts may read during business hours if trust_score >= 80
allow if {
    input.subject.role == "analyst"
    input.subject.department == "finance"
    input.action == "read"
    is_business_hours(input.context.environment_time)
    input.trust_score >= 80
}

# Helper: business hours (09:00-17:00 UTC)
is_business_hours(ts) if {
    parts := split(ts, "T")[1]
    hour := to_number(split(parts, ":")[0])
    hour >= 9
    hour < 17
}